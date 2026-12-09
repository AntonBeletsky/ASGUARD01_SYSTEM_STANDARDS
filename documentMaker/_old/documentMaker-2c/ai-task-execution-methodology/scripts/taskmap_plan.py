#!/usr/bin/env python3
"""
Phase 3 helper: turn a task map into the ordered execution checklist, the status
table, and the "stop package" shown to the user before anything is executed.

Usage:
    python taskmap_plan.py <task_map.json>                   ordered checklist (markdown)
    python taskmap_plan.py <task_map.json> --status          status table (Phase 5 report)
    python taskmap_plan.py <task_map.json> --stop-package    what to show at the Phase 3 stop
    python taskmap_plan.py <task_map.json> --set ID=STATUS   update statuses in the file
                                                             (repeat --set; statuses: pending,
                                                             in-progress, done, blocked,
                                                             skipped, wontfix)
    add --json to any mode for machine-readable output

Order: milestones in the order of meta.milestones, each in its declared `order`.  Issues
outside any milestone (or maps without milestones) are ordered by: hard prerequisites
(`requires`) first, then severity (CRITICAL first), then the issue with more domino
`dependencies`/`coupled_with`, then id.  A requires cycle, or a requires that points to
something scheduled later, is reported as a problem.

Exit codes:  0 ok   1 the map has ordering problems   2 usage error / unreadable map
"""
import heapq
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import decode_bytes, safe_stdout  # noqa: E402
from validate_task_map import VALID_STATUS, _find_cycle  # noqa: E402

SEV_RANK = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}
MARK = {"pending": "[ ]", "in-progress": "[~]", "done": "[x]", "blocked": "[!]",
        "skipped": "[-]", "wontfix": "[-]"}


def load_map(path):
    with open(path, "rb") as handle:
        data = json.loads(decode_bytes(handle.read()).text)
    if not isinstance(data, dict) or not isinstance(data.get("files"), list):
        raise ValueError("not a task map (no 'files' list)")
    return data


def _issue_list(data):
    out = []
    for entry in data.get("files", []):
        if not isinstance(entry, dict):
            continue
        for issue in entry.get("issues", []) if isinstance(entry.get("issues"), list) else []:
            if isinstance(issue, dict) and isinstance(issue.get("id"), str):
                out.append((entry.get("file", "?"), issue))
    return out


def _strs(value):
    return [x for x in value if isinstance(x, str)] if isinstance(value, list) else []


def build_order(data):
    """Return (groups, problems, index).  groups = [(milestone_id|None, goal, [issue ids])]."""
    problems = []
    index = dict((i["id"], (f, i)) for f, i in _issue_list(data))
    requires = dict((iid, [x for x in _strs(i.get("requires")) if x in index and x != iid])
                    for iid, (_, i) in index.items())
    cycle = _find_cycle(requires)
    if cycle:
        problems.append("requires cycle: %s" % " -> ".join(cycle))

    def weight(iid):
        issue = index[iid][1]
        deps = issue.get("dependencies")
        return (len(deps) if isinstance(deps, list) else 0) + len(_strs(issue.get("coupled_with")))

    def computed(ids):
        ids = list(ids)
        inside = set(ids)
        indeg = dict((x, sum(1 for y in requires[x] if y in inside)) for x in ids)
        users = dict((x, []) for x in ids)
        for x in ids:
            for y in requires[x]:
                if y in inside:
                    users[y].append(x)
        heap = [(SEV_RANK.get(index[x][1].get("severity"), 9), -weight(x), x) for x in ids if indeg[x] == 0]
        heapq.heapify(heap)
        out = []
        while heap:
            _, _, x = heapq.heappop(heap)
            out.append(x)
            for z in users[x]:
                indeg[z] -= 1
                if indeg[z] == 0:
                    heapq.heappush(heap, (SEV_RANK.get(index[z][1].get("severity"), 9), -weight(z), z))
        leftover = sorted(x for x in ids if x not in out)
        return out + leftover

    meta = data.get("meta") if isinstance(data.get("meta"), dict) else {}
    ms = meta.get("milestones")
    groups = []
    if isinstance(ms, dict) and ms:
        placed = set()
        for mid, m in ms.items():
            order = [x for x in _strs(m.get("order") if isinstance(m, dict) else None)
                     if x in index and x not in placed]
            placed.update(order)
            groups.append((mid, m.get("goal", "") if isinstance(m, dict) else "", order))
        rest = [x for x in index if x not in placed]
        if rest:
            groups.append((None, "(not in any milestone)", computed(rest)))
        position, n = {}, 0
        for _, _, order in groups:
            for x in order:
                position[x] = n
                n += 1
        for x, reqs in requires.items():
            for y in reqs:
                if position.get(y, -1) > position.get(x, 1 << 30):
                    problems.append("%s requires %s, which is scheduled later" % (x, y))
    else:
        groups.append((None, "", computed(index.keys())))
    return groups, problems, index


def _summary(issue, width=90):
    text = " ".join(str(issue.get("expected") or issue.get("current") or "").split())
    return text if len(text) <= width else text[:width - 3] + "..."


def render_checklist(data, groups, index):
    meta = data.get("meta") if isinstance(data.get("meta"), dict) else {}
    lines = ["# Execution checklist" + (" — %s" % meta["guide_version"] if meta.get("guide_version") else ""), ""]
    for mid, goal, order in groups:
        title = "## %s" % (mid if mid else "Unscheduled")
        if goal:
            title += " — %s" % goal
        lines += [title + "  (%d issue(s))" % len(order), ""]
        by_file = {}
        for iid in order:
            by_file.setdefault(index[iid][0], []).append(iid)
        for fname, ids in by_file.items():
            lines.append("### %s" % fname)
            for iid in ids:
                issue = index[iid][1]
                size = " (%s)" % issue["effort"] if issue.get("effort") else ""
                lines.append("- %s `%s` %s %s%s — %s" % (MARK.get(issue.get("status"), "[ ]"), iid,
                             issue.get("severity", "?"), issue.get("change_type", "?"), size, _summary(issue)))
                reqs = _strs(issue.get("requires"))
                if reqs:
                    lines.append("    - after: %s" % ", ".join(
                        "%s (%s)" % (r, index[r][1].get("status")) if r in index else r for r in reqs))
                if issue.get("blocked_by"):
                    lines.append("    - blocked by: %s" % (
                        issue["blocked_by"] if isinstance(issue["blocked_by"], str) else ", ".join(_strs(issue["blocked_by"]))))
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def status_table(data, groups, index):
    def count(ids):
        c = {}
        for x in ids:
            s = index[x][1].get("status", "pending")
            c[s] = c.get(s, 0) + 1
        return c

    def fmt(c, total):
        done = c.get("done", 0)
        rest = ", ".join("%d %s" % (n, s) for s, n in sorted(c.items()) if s != "done")
        return "%d/%d done%s" % (done, total, (", " + rest) if rest else "")

    out = {"milestones": [], "files": [], "overall": {}}
    for mid, goal, order in groups:
        out["milestones"].append({"milestone": mid, "goal": goal, "total": len(order), "counts": count(order)})
    files = {}
    for iid, (fname, _) in index.items():
        files.setdefault(fname, []).append(iid)
    for fname, ids in sorted(files.items()):
        out["files"].append({"file": fname, "total": len(ids), "counts": count(ids)})
    out["overall"] = {"total": len(index), "counts": count(index.keys())}
    lines = ["Status by milestone"]
    for m in out["milestones"]:
        lines.append("  %-10s %s" % (m["milestone"] or "unscheduled", fmt(m["counts"], m["total"])))
    lines += ["", "Status by file"]
    for f in out["files"]:
        lines.append("  %-44s %s" % (f["file"], fmt(f["counts"], f["total"])))
    total = out["overall"]["total"]
    done = out["overall"]["counts"].get("done", 0)
    lines += ["", "Overall: %d/%d done (%d%%)" % (done, total, (100 * done // total) if total else 0)]
    return out, "\n".join(lines) + "\n"


def stop_package(data, groups, index):
    """The message shown when work stops for the user: a plan stop (nothing done yet)
    or a checkpoint (some issues already done).  Only unfinished milestones are offered."""
    meta = data.get("meta") if isinstance(data.get("meta"), dict) else {}
    sev, status = {}, {}
    for _, issue in index.values():
        sev[issue.get("severity", "?")] = sev.get(issue.get("severity", "?"), 0) + 1
        status[issue.get("status", "pending")] = status.get(issue.get("status", "pending"), 0) + 1
    started = any(status.get(k) for k in ("done", "in-progress", "skipped", "wontfix"))
    open_states = ("pending", "in-progress", "blocked")
    unfinished = lambda ids: any(index[i][1].get("status", "pending") in open_states for i in ids)
    ms_ids = [mid for mid, _, order in groups if mid and unfinished(order)]
    if started:
        lines = ["CHECKPOINT — %d of %d issue(s) done." % (status.get("done", 0), len(index)), ""]
    else:
        lines = ["PLAN READY — nothing has been changed yet.", ""]
    lines.append("Issues: %d (%s)" % (len(index), ", ".join(
        "%d %s" % (n, s) for s, n in sorted(sev.items(), key=lambda kv: SEV_RANK.get(kv[0], 9)))))
    if started:
        lines.append("Status: " + ", ".join("%d %s" % (n, s) for s, n in sorted(status.items())))
    if any(mid for mid, _, _ in groups):
        lines.append("Milestones: " + "; ".join(
            "%s (%d%s)" % (mid, len(order), ", finished" if not unfinished(order) else "")
            for mid, _, order in groups if mid))
    decisions = [d for d in (meta.get("decisions") or []) if isinstance(d, dict) and d.get("status", "open") == "open"]
    if decisions:
        lines += ["", "Open decisions (recommended answer in brackets):"]
        for d in decisions:
            lines.append("  %s  %s%s" % (d.get("id", "?"), d.get("question", ""),
                                         "  [%s]" % d["recommendation"] if d.get("recommendation") else ""))
    blocked = [(iid, i) for iid, (_, i) in index.items() if i.get("status") == "blocked" or i.get("blocked_by")]
    if blocked:
        lines += ["", "Waiting on you:"]
        for iid, i in blocked:
            b = i.get("blocked_by")
            lines.append("  %s: %s" % (iid, b if isinstance(b, str) else ", ".join(_strs(b)) or "blocked"))
    remaining = [iid for _, _, order in groups for iid in order
                 if index[iid][1].get("status", "pending") in open_states]
    lines += ["", "To continue, reply with one of:", "  go all" + ("   (everything still open)" if started else "")]
    for mid in ms_ids:
        lines.append("  go %s" % mid)
    for later in ms_ids[1:]:
        lines.append("  go %s-%s" % (ms_ids[0], later))
    lines += ["  go <issue ids>   e.g. go %s" % (",".join(remaining[:2]) or "ID-1,ID-2"), "",
              "Until you reply, no further file in the project is touched." if started
              else "Until you reply, no file in the project is touched."]
    return "\n".join(lines) + "\n"


def set_statuses(data, assignments):
    """Apply ['ID=STATUS', ...] in memory.  Returns (changes, problems)."""
    index = dict((i["id"], i) for _, i in _issue_list(data))
    changes, problems = [], []
    for item in assignments:
        if "=" not in item:
            problems.append("bad --set %r (use ID=STATUS)" % item)
            continue
        iid, status = item.split("=", 1)
        if iid not in index:
            problems.append("unknown issue id %r" % iid)
        elif status not in VALID_STATUS:
            problems.append("invalid status %r for %s (use one of %s)" % (status, iid, sorted(VALID_STATUS)))
        else:
            changes.append((iid, index[iid].get("status"), status))
            index[iid]["status"] = status
    return changes, problems


def main(argv=None):
    safe_stdout()
    argv = list(sys.argv[1:] if argv is None else argv)
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    mode, as_json, sets, positional, i = "checklist", False, [], [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--status":
            mode = "status"
        elif a == "--stop-package":
            mode = "stop"
        elif a == "--json":
            as_json = True
        elif a == "--set":
            i += 1
            if i >= len(argv):
                print("--set needs ID=STATUS")
                return 2
            sets.append(argv[i])
            mode = "set"
        elif a.startswith("--"):
            print("Unknown option %s" % a)
            return 2
        else:
            positional.append(a)
        i += 1
    if len(positional) != 1:
        print(__doc__.split("Order:")[0].strip())
        return 2
    try:
        data = load_map(positional[0])
    except (OSError, ValueError) as e:
        print("Could not read the map: %s" % e)
        return 2

    if mode == "set":
        changes, problems = set_statuses(data, sets)
        if problems:
            for p in problems:
                print("  - %s" % p)
            return 2
        with open(positional[0], "w", encoding="utf-8", newline="\n") as handle:
            handle.write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        for iid, old, new in changes:
            print("%s: %s -> %s" % (iid, old, new))
        return 0

    groups, problems, index = build_order(data)
    if as_json:
        payload = {"order": [{"milestone": m, "goal": g, "issues": o} for m, g, o in groups], "problems": problems}
        if mode == "status":
            payload["status"] = status_table(data, groups, index)[0]
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    elif mode == "status":
        sys.stdout.write(status_table(data, groups, index)[1])
    elif mode == "stop":
        sys.stdout.write(stop_package(data, groups, index))
    else:
        sys.stdout.write(render_checklist(data, groups, index))
    if problems and not as_json:
        print("\nOrdering problems:")
        for p in problems:
            print("  - %s" % p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
