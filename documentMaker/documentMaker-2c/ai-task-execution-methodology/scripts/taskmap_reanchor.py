#!/usr/bin/env python3
"""
Phase 4 helper: re-locate line anchors in a task map after files were edited.

Every edit shifts the lines below it, so after the first pass the numbers in a map are
stale.  Each issue keeps a verbatim location.context; this script finds that text again
and moves the issue's line range by the same distance.

Usage:
    python taskmap_reanchor.py <task_map.json> --root DIR [--write] [--json]

For every issue:
  ok         the context is still inside the recorded range - nothing to do
  moved      the context was found elsewhere (exactly one nearest match) - range shifted
  ambiguous  several equally near matches - NOT guessed; make the context more specific
  missing    the context no longer occurs in the file (was it the line you just rewrote?)
Without --write nothing is changed (a report only).  With --write the map is updated;
meta.source hashes are refreshed only when every issue could be resolved.
`context_line` (the line the context was found on when the map was built, written by
taskmap_build.py) is the exact reference for measuring drift.  Maps without it (v1 maps)
are treated more cautiously: a context still anywhere inside the recorded range counts as
ok, and when it has to be searched for, the start of the range is assumed to be where it was.

Exit codes:  0 everything resolved   1 ambiguous/missing issues remain   2 usage error
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import BinaryFileError, decode_bytes, safe_stdout, sha256_bytes, split_lines  # noqa: E402


def reanchor(data, root):
    """Compute (and apply in memory) the new anchors.  Returns (rows, all_resolved)."""
    cache = {}

    def load(rel):
        if rel not in cache:
            try:
                with open(os.path.join(root, rel), "rb") as handle:
                    raw = handle.read()
                lines = split_lines(decode_bytes(raw).text)
                cache[rel] = (lines, sha256_bytes(raw))
            except (OSError, BinaryFileError):
                cache[rel] = None
        return cache[rel]

    rows = []
    for entry in data.get("files", []):
        rel = entry.get("file")
        for issue in entry.get("issues", []):
            loc = issue.get("location") or {}
            lines_d = loc.get("lines") or {}
            ctx, start, end = loc.get("context"), lines_d.get("start"), lines_d.get("end")
            row = {"id": issue.get("id"), "file": rel, "status": "", "old": [start, end], "new": None}
            loaded = load(rel)
            if loaded is None:
                row["status"] = "file-missing"
            elif not (isinstance(ctx, str) and ctx and isinstance(start, int) and isinstance(end, int)):
                row["status"] = "missing"
            else:
                lines = loaded[0]
                count = len(lines) - 1 if lines and lines[-1] == "" else len(lines)
                origin = loc.get("context_line") if isinstance(loc.get("context_line"), int) else None
                if origin is not None:
                    holds = 1 <= origin <= count and ctx in lines[origin - 1]
                else:
                    holds = end <= count and any(ctx in lines[k - 1] for k in range(start, end + 1))
                if holds:
                    row["status"] = "ok"
                    if end > count:                      # the file shrank under the range
                        new_end = max(start, count)
                        row.update(status="moved", new=[min(start, new_end), new_end], delta=0)
                        lines_d["start"], lines_d["end"] = row["new"]
                else:
                    cands = [k for k in range(1, count + 1) if ctx in lines[k - 1]]
                    if not cands:
                        row["status"] = "missing"
                    else:
                        base = origin if origin is not None else start
                        ranked = sorted((abs(k - base), k) for k in cands)
                        if len(ranked) > 1 and ranked[0][0] == ranked[1][0]:
                            row["status"] = "ambiguous"
                            row["candidates"] = [k for d, k in ranked if d == ranked[0][0]]
                        else:
                            found = ranked[0][1]
                            delta = found - base
                            new_start = max(1, start + delta)
                            new_end = min(count, max(new_start, end + delta))
                            new_start = min(new_start, new_end)
                            row.update(status="moved", new=[new_start, new_end], delta=delta)
                            if origin is None:
                                row["approximate"] = True        # the old context line was only assumed
                            lines_d["start"], lines_d["end"] = new_start, new_end
                            loc["context_line"] = found
            rows.append(row)
    resolved = all(r["status"] in ("ok", "moved") for r in rows)
    if resolved:
        meta = data.get("meta") if isinstance(data.get("meta"), dict) else {}
        for s in meta.get("source", []) if isinstance(meta.get("source"), list) else []:
            loaded = load(s.get("file"))
            if loaded is not None:
                s["sha256"] = loaded[1]
    return rows, resolved


def main(argv=None):
    safe_stdout()
    argv = list(sys.argv[1:] if argv is None else argv)
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    root, write, as_json, positional, i = None, False, False, [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--root":
            i += 1
            if i >= len(argv):
                print("Usage: python taskmap_reanchor.py <task_map.json> --root DIR [--write] [--json]")
                return 2
            root = argv[i]
        elif a == "--write":
            write = True
        elif a == "--json":
            as_json = True
        elif a.startswith("--"):
            print("Unknown option %s" % a)
            return 2
        else:
            positional.append(a)
        i += 1
    if len(positional) != 1 or root is None:
        print("Usage: python taskmap_reanchor.py <task_map.json> --root DIR [--write] [--json]")
        return 2
    try:
        with open(positional[0], "rb") as handle:
            data = json.loads(decode_bytes(handle.read()).text)
    except (OSError, ValueError) as e:
        print("Could not read the map: %s" % e)
        return 2
    if not isinstance(data, dict) or not isinstance(data.get("files"), list):
        print("Not a task map (no 'files' list)")
        return 2

    rows, resolved = reanchor(data, root)
    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    if write:
        with open(positional[0], "w", encoding="utf-8", newline="\n") as handle:
            handle.write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")

    if as_json:
        print(json.dumps({"resolved": resolved, "written": write, "counts": counts, "issues": rows},
                         indent=2, ensure_ascii=False))
    else:
        for r in rows:
            if r["status"] == "ok":
                continue
            line = "  %-12s %s (%s)" % (r["status"], r["id"], r["file"])
            if r["status"] == "moved":
                line += ": lines %s -> %s (%+d)" % (r["old"], r["new"], r["delta"])
                if r.get("approximate"):
                    line += "  (approximate: this map has no context_line; check the range by eye)"
            if r["status"] == "ambiguous":
                line += ": equally near matches at lines %s" % r["candidates"]
            print(line)
        print("Anchors: " + ", ".join("%d %s" % (n, s) for s, n in sorted(counts.items())))
        if resolved:
            print("All anchors resolved%s." % ("; map updated and source hashes refreshed" if write
                                               else " (dry run: pass --write to update the map)"))
        else:
            print("Unresolved anchors remain: fix those contexts, then run again."
                  + ("  (Moved anchors were written; source hashes were NOT refreshed.)" if write else ""))
    return 0 if resolved else 1


if __name__ == "__main__":
    sys.exit(main())
