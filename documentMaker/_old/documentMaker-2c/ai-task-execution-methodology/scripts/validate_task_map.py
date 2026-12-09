#!/usr/bin/env python3
"""
Validate a task map against the rules in references/task-map-schema.md.

Usage:
    python validate_task_map.py <task_map.json> [--root DIR] [--json]

Always checked (v1 and v2 maps):
  * structure and types (never crashes on malformed input - it reports it);
  * required fields, enums, unique ids, location.lines are integers with 1 <= start <= end,
    location.context is a string of at most 120 characters;
  * meta.total_issues equals the number of issues in the map;
  * every dependencies[].issue_id exists and is not the issue itself.

With --root DIR (the directory the map's file paths are relative to) also checked:
  * the file exists, the line range lies inside it, and location.context appears
    VERBATIM inside that range;
  * meta.source[].sha256 still matches the file - if not, the line numbers are stale:
    run taskmap_reanchor.py.

Schema v2 maps (meta.schema_version = 2) are also checked for: effort / confidence /
evidence / target / blocked_by types, requires + coupled_with references and cycles in
requires, meta.milestones (each issue in exactly one milestone, requires never pointing
to a later one), meta.decisions, and the evidence rule (CRITICAL / HIGH issues carry
evidence or an explicit "unverified": true).  v1 maps keep validating as before; fields
this script does not know are ignored.

Exit codes:  0 valid   1 problems found   2 usage error
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import BinaryFileError, decode_bytes, safe_stdout, sha256_bytes, split_lines  # noqa: E402

REQUIRED_ISSUE_FIELDS = [
    "id", "category", "severity", "change_type", "location",
    "current", "expected", "status",
]
VALID_SEVERITY = {"CRITICAL", "HIGH", "MEDIUM", "LOW"}
VALID_CHANGE_TYPE = {"RENAME", "DELETE", "REPLACE", "ADD", "MOVE"}
VALID_STATUS = {"pending", "in-progress", "done", "blocked", "skipped", "wontfix"}
VALID_EFFORT = {"S", "M", "L"}
VALID_CONFIDENCE = {"confirmed", "likely", "possible"}
VALID_EVIDENCE_TYPE = {"repro", "code-read", "external", "user-material"}
VALID_TARGET_KIND = {"existing", "new"}
VALID_DECISION_STATUS = {"open", "decided", "deferred"}
SCHEMA_VERSIONS = (1, 2)
MAX_CONTEXT_LEN = 120


class Report(object):
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.stats = {}
        self.schema_version = 1
        self.anchors_checked = False

    def error(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)


def _is_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def _member(value, valid):
    """value in valid, but safe for unhashable junk (lists, dicts) coming from bad JSON."""
    return isinstance(value, str) and value in valid


def _is_str_list(x):
    return isinstance(x, list) and all(isinstance(i, str) and i for i in x)


def _check_location(r, label, loc):
    lines = loc.get("lines")
    if not isinstance(lines, dict) or "start" not in lines or "end" not in lines:
        r.error("%s: location.lines missing start/end" % label)
    else:
        start, end = lines.get("start"), lines.get("end")
        if not (_is_int(start) and _is_int(end)):
            r.error("%s: location.lines.start and .end must be integers" % label)
        elif start < 1:
            r.error("%s: location.lines.start must be >= 1 (got %d)" % (label, start))
        elif start > end:
            r.error("%s: location.lines start (%d) is greater than end (%d)" % (label, start, end))
    context = loc.get("context")
    if context is None:
        r.error("%s: location.context missing" % label)
    elif not isinstance(context, str):
        r.error("%s: location.context must be a string" % label)
    elif len(context) > MAX_CONTEXT_LEN:
        r.error("%s: location.context is %d chars, max is %d" % (label, len(context), MAX_CONTEXT_LEN))
    if "context_line" in loc and not (_is_int(loc["context_line"]) and loc["context_line"] >= 1):
        r.error("%s: location.context_line must be an integer >= 1" % label)
    if "scope" in loc and not isinstance(loc["scope"], str):
        r.error("%s: location.scope must be a string" % label)


def _check_v2_fields(r, label, issue):
    if "effort" in issue and not _member(issue["effort"], VALID_EFFORT):
        r.error("%s: invalid effort %r (use S, M or L)" % (label, issue["effort"]))
    if "confidence" in issue and not _member(issue["confidence"], VALID_CONFIDENCE):
        r.error("%s: invalid confidence %r" % (label, issue["confidence"]))
    if "unverified" in issue and not isinstance(issue["unverified"], bool):
        r.error("%s: 'unverified' must be true or false" % label)
    if "acceptance" in issue and not isinstance(issue["acceptance"], str):
        r.error("%s: 'acceptance' must be a string" % label)
    if "milestone" in issue and not (isinstance(issue["milestone"], str) and issue["milestone"]):
        r.error("%s: 'milestone' must be a non-empty string" % label)
    for key in ("requires", "coupled_with"):
        if key in issue and not _is_str_list(issue[key]):
            r.error("%s: '%s' must be a list of issue ids" % (label, key))
    if "blocked_by" in issue:
        b = issue["blocked_by"]
        if not (isinstance(b, str) or _is_str_list(b)):
            r.error("%s: 'blocked_by' must be a string or a list of strings" % label)
    if "evidence" in issue:
        ev = issue["evidence"]
        if not isinstance(ev, list):
            r.error("%s: 'evidence' must be a list" % label)
        else:
            for i, item in enumerate(ev):
                if not isinstance(item, dict):
                    r.error("%s: evidence[%d] is not an object" % (label, i))
                    continue
                if not (isinstance(item.get("id"), str) and item["id"]):
                    r.error("%s: evidence[%d] needs a non-empty 'id'" % (label, i))
                if not _member(item.get("type"), VALID_EVIDENCE_TYPE):
                    r.error("%s: evidence[%d] has invalid type %r" % (label, i, item.get("type")))
                if "ref" in item and not isinstance(item["ref"], str):
                    r.error("%s: evidence[%d].ref must be a string" % (label, i))
                if "verified" in item and not isinstance(item["verified"], bool):
                    r.error("%s: evidence[%d].verified must be true or false" % (label, i))
    if "target" in issue:
        t = issue["target"]
        if not isinstance(t, dict) or not _member(t.get("kind"), VALID_TARGET_KIND) \
                or not (isinstance(t.get("path"), str) and t["path"]):
            r.error("%s: 'target' must be {\"kind\": \"existing\"|\"new\", \"path\": \"...\"}" % label)
    if issue.get("severity") in ("CRITICAL", "HIGH"):
        has_ev = isinstance(issue.get("evidence"), list) and len(issue["evidence"]) > 0
        if not has_ev and issue.get("unverified") is not True:
            r.error("%s: %s issue needs evidence (or an explicit \"unverified\": true)"
                    % (label, issue["severity"]))


def _find_cycle(graph):
    """Return one cycle (list of ids, first == last) in a dict id -> [ids], or None."""
    WHITE, GREY, BLACK = 0, 1, 2
    color = dict((n, WHITE) for n in graph)
    stack = []

    def visit(n):
        color[n] = GREY
        stack.append(n)
        for m in graph.get(n, []):
            if m not in color:
                continue
            if color[m] == GREY:
                return stack[stack.index(m):] + [m]
            if color[m] == WHITE:
                found = visit(m)
                if found:
                    return found
        stack.pop()
        color[n] = BLACK
        return None

    for node in list(graph):
        if color[node] == WHITE:
            found = visit(node)
            if found:
                return found
    return None


def _check_milestones(r, meta, index):
    ms = meta.get("milestones")
    if ms is None:
        return
    if not isinstance(ms, dict):
        r.error("meta.milestones must be an object {id: {goal, order: [...]}}")
        return
    position = {}
    for mi, (mid, m) in enumerate(ms.items()):
        if not isinstance(m, dict) or not isinstance(m.get("order"), list):
            r.error("meta.milestones.%s must be an object with an 'order' list" % mid)
            continue
        for pos, iid in enumerate(m["order"]):
            if not isinstance(iid, str) or iid not in index:
                r.error("meta.milestones.%s.order lists unknown issue id %r" % (mid, iid))
            elif iid in position:
                r.error("issue %s is listed more than once in meta.milestones" % iid)
            else:
                position[iid] = (mi, pos, mid)
    for iid, (fname, issue) in index.items():
        if iid not in position:
            r.error("%s/%s: not listed in any milestone of meta.milestones" % (fname, iid))
            continue
        declared = issue.get("milestone")
        if isinstance(declared, str) and declared != position[iid][2]:
            r.error("%s/%s: milestone field says %r but meta.milestones lists it under %r"
                    % (fname, iid, declared, position[iid][2]))
    for iid, (fname, issue) in index.items():
        reqs = issue.get("requires")
        if not _is_str_list(reqs) or iid not in position:
            continue
        for dep_id in reqs:
            if dep_id in position and (position[dep_id][0], position[dep_id][1]) > (position[iid][0], position[iid][1]):
                r.error("%s/%s: requires %s, but %s is scheduled later (%s)"
                        % (fname, iid, dep_id, dep_id, position[dep_id][2]))


def _check_decisions(r, meta):
    decisions = meta.get("decisions")
    if decisions is None:
        return
    if not isinstance(decisions, list):
        r.error("meta.decisions must be a list")
        return
    seen = set()
    for i, d in enumerate(decisions):
        if not isinstance(d, dict) or not isinstance(d.get("id"), str) or not isinstance(d.get("question"), str):
            r.error("meta.decisions[%d] needs string 'id' and 'question'" % i)
            continue
        if d["id"] in seen:
            r.error("meta.decisions: duplicate id %r" % d["id"])
        seen.add(d["id"])
        if "status" in d and not _member(d["status"], VALID_DECISION_STATUS):
            r.error("meta.decisions[%d]: invalid status %r" % (i, d["status"]))


def _check_source_list(r, meta):
    src = meta.get("source")
    if src is None:
        return []
    ok = []
    if not isinstance(src, list):
        r.error("meta.source must be a list of {file, sha256}")
        return ok
    for i, s in enumerate(src):
        if not (isinstance(s, dict) and isinstance(s.get("file"), str) and s["file"]
                and isinstance(s.get("sha256"), str) and re.match(r"^[0-9a-f]{64}$", s["sha256"])):
            r.error("meta.source[%d] must be {\"file\": ..., \"sha256\": <64 hex chars>}" % i)
        else:
            ok.append(s)
    return ok


def _check_against_files(r, entries, sources, root):
    cache = {}

    def load(file_name):
        if file_name not in cache:
            path = os.path.join(root, file_name)
            try:
                with open(path, "rb") as handle:
                    data = handle.read()
            except OSError:
                cache[file_name] = ("missing", None, None, None)
                return cache[file_name]
            try:
                lines = split_lines(decode_bytes(data).text)
            except BinaryFileError:
                cache[file_name] = ("binary", None, None, sha256_bytes(data))
                return cache[file_name]
            n = len(lines) - 1 if lines and lines[-1] == "" else len(lines)
            cache[file_name] = ("ok", lines, n, sha256_bytes(data))
        return cache[file_name]

    reported = set()
    for fname, iid, issue in entries:
        state, lines, count, _ = load(fname)
        if state != "ok":
            if fname not in reported:
                r.error("%s: %s under --root %s" % (
                    fname, "file not found" if state == "missing" else "file is binary", root))
                reported.add(fname)
            continue
        loc = issue.get("location")
        if not isinstance(loc, dict) or not isinstance(loc.get("lines"), dict):
            continue
        start, end = loc["lines"].get("start"), loc["lines"].get("end")
        ctx = loc.get("context")
        if not (_is_int(start) and _is_int(end) and 1 <= start <= end and isinstance(ctx, str)):
            continue
        if end > count:
            r.error("%s/%s: location.lines end (%d) is beyond the end of the file (%d lines)"
                    % (fname, iid, end, count))
            continue
        if not any(ctx in lines[k - 1] for k in range(start, end + 1)):
            shown = ctx if len(ctx) <= 60 else ctx[:57] + "..."
            r.error("%s/%s: location.context %r not found inside lines %d-%d"
                    % (fname, iid, shown, start, end))
    for s in sources:
        state, _, _, digest = load(s["file"])
        if state == "missing":
            r.error("meta.source: %s not found under --root %s" % (s["file"], root))
        elif digest is not None and digest != s["sha256"]:
            r.error("stale anchors: %s has changed since the map was built (sha256 differs); "
                    "run taskmap_reanchor.py" % s["file"])


def check_map(data, root=None):
    """Validate parsed map data.  Returns a Report; never raises for bad input."""
    r = Report()
    if not isinstance(data, dict):
        r.error("Top-level value must be a JSON object")
        return r

    version = 1
    meta = data.get("meta")
    if not isinstance(meta, dict):
        r.error("Top-level 'meta' key is missing or is not an object")
        meta = {}
    else:
        sv = meta.get("schema_version", 1)
        if not _is_int(sv) or sv not in SCHEMA_VERSIONS:
            r.error("meta.schema_version must be 1 or 2, got %r" % (sv,))
        else:
            version = sv
        if not (isinstance(meta.get("guide_version"), str) and meta["guide_version"]):
            r.error("meta.guide_version is missing or is not a non-empty string")
        if not (_is_int(meta.get("total_issues")) and meta["total_issues"] >= 0):
            r.error("meta.total_issues is missing or is not a non-negative integer")
    r.schema_version = version

    files = data.get("files")
    if not isinstance(files, list):
        r.error("Top-level 'files' key is missing or is not a list")
        return r

    index = {}      # issue id -> (file name, issue)
    entries = []    # (file name, issue id, issue) in map order
    seen_files = set()
    for fi, file_entry in enumerate(files):
        if not isinstance(file_entry, dict):
            r.error("files[%d] is not an object" % fi)
            continue
        file_name = file_entry.get("file")
        if not (isinstance(file_name, str) and file_name.strip()):
            r.error("files[%d]: 'file' is missing or is not a non-empty string" % fi)
            file_name = "<unnamed file>"
        if file_name in seen_files:
            r.warn("%s: appears in more than one 'files' entry" % file_name)
        seen_files.add(file_name)
        issues = file_entry.get("issues", [])
        if not isinstance(issues, list):
            r.error("%s: 'issues' is not a list" % file_name)
            continue
        for ii, issue in enumerate(issues):
            if not isinstance(issue, dict):
                r.error("%s: issues[%d] is not an object" % (file_name, ii))
                continue
            issue_id = issue.get("id")
            if not (isinstance(issue_id, str) and issue_id):
                issue_id = "<missing id>"
                if "id" in issue:
                    r.error("%s/%s: id must be a non-empty string" % (file_name, issue_id))
            label = "%s/%s" % (file_name, issue_id)
            entries.append((file_name, issue_id, issue))

            missing = [f for f in REQUIRED_ISSUE_FIELDS if f not in issue]
            if missing:
                r.error("%s: missing field(s) %s" % (label, missing))
            if issue_id in index:
                r.error("%s: duplicate id" % label)
            else:
                index[issue_id] = (file_name, issue)

            for fld, valid in (("severity", VALID_SEVERITY), ("change_type", VALID_CHANGE_TYPE),
                               ("status", VALID_STATUS)):
                v = issue.get(fld)
                if v is not None and not (isinstance(v, str) and v in valid):
                    r.error("%s: invalid %s '%s'" % (label, fld, v))
            if "category" in issue and not (isinstance(issue["category"], str) and issue["category"]):
                r.error("%s: category must be a non-empty string" % label)
            for fld in ("current", "expected"):
                if fld in issue and not isinstance(issue[fld], str):
                    r.error("%s: '%s' must be a string" % (label, fld))
            if "location" in issue:
                if isinstance(issue["location"], dict):
                    _check_location(r, label, issue["location"])
                else:
                    r.error("%s: 'location' is not an object" % label)
            if "dependencies" in issue and not isinstance(issue["dependencies"], list):
                r.error("%s: 'dependencies' is not a list" % label)
            if version >= 2:
                _check_v2_fields(r, label, issue)

    if _is_int(meta.get("total_issues")) and meta["total_issues"] != len(entries):
        r.error("meta.total_issues is %d but the map contains %d issue(s)" % (meta["total_issues"], len(entries)))

    # Relations: dependencies (domino sites), then v2 requires / coupled_with.
    for fname, iid, issue in entries:
        label = "%s/%s" % (fname, iid)
        deps = issue.get("dependencies")
        for dep in (deps if isinstance(deps, list) else []):
            if not isinstance(dep, dict):
                r.error("%s: dependency is not an object" % label)
                continue
            dep_id = dep.get("issue_id")
            if not dep_id:
                r.error("%s: dependency has no 'issue_id' (descriptive-only domino — see anti-patterns.md)" % label)
            elif not isinstance(dep_id, str) or dep_id not in index:
                r.error("%s: dependency references unknown issue_id '%s'" % (label, dep_id))
            elif dep_id == iid:
                r.error("%s: dependency references the issue itself" % label)
            else:
                dep_file = dep.get("file")
                if isinstance(dep_file, str) and dep_file != index[dep_id][0]:
                    msg = "%s: dependency file '%s' differs from the file '%s' of issue %s" % (
                        label, dep_file, index[dep_id][0], dep_id)
                    (r.error if version >= 2 else r.warn)(msg)
        if version >= 2:
            for key in ("requires", "coupled_with"):
                refs = issue.get(key)
                for ref in (refs if _is_str_list(refs) else []):
                    if ref not in index:
                        r.error("%s: %s references unknown issue id '%s'" % (label, key, ref))
                    elif ref == iid:
                        r.error("%s: %s references the issue itself" % (label, key))

    if version >= 2:
        graph = {}
        for fname, iid, issue in entries:
            reqs = issue.get("requires")
            graph[iid] = [x for x in (reqs if _is_str_list(reqs) else []) if x in index and x != iid]
        cycle = _find_cycle(graph)
        if cycle:
            r.error("requires cycle: %s" % " -> ".join(cycle))
        _check_milestones(r, meta, index)
        _check_decisions(r, meta)

    sources = _check_source_list(r, meta)
    if root is not None:
        r.anchors_checked = True
        _check_against_files(r, entries, sources, root)

    sev, status = {}, {}
    for _, _, issue in entries:
        sev[str(issue.get("severity"))] = sev.get(str(issue.get("severity")), 0) + 1
        status[str(issue.get("status"))] = status.get(str(issue.get("status")), 0) + 1
    r.stats = {"issues": len(entries), "files": len(seen_files), "by_severity": sev, "by_status": status}
    return r


def validate_file(map_path, root=None):
    """Read, parse and check a map file.  Returns a Report."""
    r = Report()
    try:
        with open(str(map_path), "rb") as handle:
            raw = handle.read()
    except OSError:
        r.error("File not found: %s" % map_path)
        return r
    try:
        text = decode_bytes(raw).text
        data = json.loads(text)
    except (ValueError, BinaryFileError) as e:
        r.error("Invalid JSON: %s" % e)
        return r
    return check_map(data, root)


def validate(map_path, root=None):
    """v1-compatible API: return a list of problem strings (empty list = valid)."""
    return validate_file(map_path, root).errors


def main(argv=None):
    safe_stdout()
    argv = list(sys.argv[1:] if argv is None else argv)
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    root, as_json, positional = None, False, []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--root":
            i += 1
            if i >= len(argv):
                print("Usage: python validate_task_map.py <task_map.json> [--root DIR] [--json]")
                return 2
            root = argv[i]
        elif a == "--json":
            as_json = True
        elif a.startswith("--"):
            print("Unknown option %s\nUsage: python validate_task_map.py <task_map.json> [--root DIR] [--json]" % a)
            return 2
        else:
            positional.append(a)
        i += 1
    if len(positional) != 1:
        print("Usage: python validate_task_map.py <path/to/task_map.json> [--root DIR] [--json]")
        return 2

    report = validate_file(positional[0], root)
    if as_json:
        print(json.dumps({"valid": not report.errors, "schema_version": report.schema_version,
                          "errors": report.errors, "warnings": report.warnings, "stats": report.stats,
                          "anchors_checked": report.anchors_checked}, indent=2, ensure_ascii=False))
        return 1 if report.errors else 0

    if not report.errors:
        print("Task map is valid: all required fields present, all ids unique, all dependencies resolve.")
        if report.schema_version >= 2:
            print("  Schema v2 rules were checked: requires/coupled_with, cycles, milestones, evidence.")
        if not report.anchors_checked:
            print("  Note: line anchors were NOT checked against files (pass --root DIR to check "
                  "contexts and source hashes).")
        for w in report.warnings:
            print("  warning: %s" % w)
        return 0

    print("Found %d problem(s):\n" % len(report.errors))
    for p in report.errors:
        print("  - %s" % p)
    for w in report.warnings:
        print("  warning: %s" % w)
    return 1


if __name__ == "__main__":
    sys.exit(main())
