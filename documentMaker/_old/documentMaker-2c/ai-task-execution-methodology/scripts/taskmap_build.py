#!/usr/bin/env python3
"""
Phase 2 helper: build a complete, valid task map from a compact "issue sheet".

Hand-written maps invite wrong contexts, wrong totals and stale hashes.  This script
reads the real files, so every location.context is copied VERBATIM from the line it
anchors, totals are counted, and meta.source fingerprints are recorded.

Usage:
    python taskmap_build.py <sheet.json> [--root DIR] [--out MAP.json]

Sheet format (JSON):
{
  "meta":   {"guide_version": "...", "methodology_version": "2.0.0",
             "milestones": {...}, "invariants": [...], "decisions": [...], ...},
  "root":   "optional - directory holding the files, relative to the sheet",
  "issues": [
    {"id": "x-01", "category": "NAMING", "severity": "HIGH", "change_type": "REPLACE",
     "file": "src/app.js",
     "anchor": {"lines": [10, 20], "regex": "function init"},
     "scope": "optional", "current": "...", "expected": "...",
     "description": "optional", "rule_ref": "optional", "dependencies": [...],
     "effort": "M", "evidence": [...], "requires": [...], ...}
  ]
}
* "anchor.regex" is optional; without it the first non-blank line of the range is used.
* Every other issue key is copied through unchanged; "status" defaults to "pending".
* The root is --root, else the sheet's "root", else the sheet's own directory.
* meta.schema_version defaults to 2.  The finished map is run through the validator
  (including the --root anchor checks); nothing is written if it would not pass.

Without --out the map is printed to stdout.  Exit codes: 0 built, 1 problems, 2 usage.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import BinaryFileError, decode_bytes, safe_stdout, sha256_bytes, split_lines  # noqa: E402
import validate_task_map  # noqa: E402

CONSUMED = {"id", "category", "severity", "change_type", "file", "anchor", "scope", "current",
            "expected", "description", "rule_ref", "dependencies"}
REQUIRED = ("id", "category", "severity", "change_type", "file", "anchor", "current", "expected")


def _read_json(path):
    with open(path, "rb") as handle:
        return json.loads(decode_bytes(handle.read()).text)


def _anchor_range(anchor):
    lines = anchor.get("lines") if isinstance(anchor, dict) else None
    if isinstance(lines, (list, tuple)) and len(lines) == 2:
        a, b = lines
    elif isinstance(lines, dict):
        a, b = lines.get("start"), lines.get("end")
    else:
        return None
    if isinstance(a, int) and isinstance(b, int) and not isinstance(a, bool) and not isinstance(b, bool):
        return a, b
    return None


def build(sheet, root, problems):
    """Return the map dict, or None when `problems` (a list) received messages."""
    meta_in = sheet.get("meta")
    issues_in = sheet.get("issues")
    if not isinstance(meta_in, dict) or not isinstance(meta_in.get("guide_version"), str):
        problems.append("sheet.meta.guide_version is required (a string)")
        meta_in = meta_in if isinstance(meta_in, dict) else {}
    if not isinstance(issues_in, list) or not issues_in:
        problems.append("sheet.issues must be a non-empty list")
        return None

    cache = {}

    def lines_of(rel):
        if rel not in cache:
            try:
                with open(os.path.join(root, rel), "rb") as handle:
                    data = handle.read()
                lines = split_lines(decode_bytes(data).text)
                cache[rel] = (lines, sha256_bytes(data))
            except OSError:
                cache[rel] = None
            except BinaryFileError:
                cache[rel] = False
        return cache[rel]

    by_file = {}
    for n, item in enumerate(issues_in):
        where = "issues[%d]" % n
        if not isinstance(item, dict):
            problems.append("%s is not an object" % where)
            continue
        where = "issues[%d] (%s)" % (n, item.get("id", "?"))
        missing = [k for k in REQUIRED if k not in item]
        if missing:
            problems.append("%s: missing %s" % (where, missing))
            continue
        rel = item["file"]
        loaded = lines_of(rel) if isinstance(rel, str) else None
        if loaded is None or loaded is False:
            problems.append("%s: file %r %s under %s" % (
                where, rel, "is binary" if loaded is False else "not found", root))
            continue
        lines = loaded[0]
        count = len(lines) - 1 if lines and lines[-1] == "" else len(lines)
        rng = _anchor_range(item["anchor"])
        if rng is None:
            problems.append("%s: anchor.lines must be [start, end] integers" % where)
            continue
        start, end = rng
        if not (1 <= start <= end <= count):
            problems.append("%s: anchor lines %d-%d are outside %s (%d lines)" % (where, start, end, rel, count))
            continue
        regex = item["anchor"].get("regex")
        found = None
        for k in range(start, end + 1):
            text = lines[k - 1]
            if regex:
                try:
                    if re.search(regex, text):
                        found = k
                        break
                except re.error as e:
                    problems.append("%s: bad anchor.regex: %s" % (where, e))
                    break
            elif text.strip():
                found = k
                break
        if found is None:
            if not any("bad anchor.regex" in p and where in p for p in problems):
                problems.append("%s: anchor %s matched nothing inside lines %d-%d of %s"
                                % (where, "regex %r" % regex if regex else "(first non-blank line)", start, end, rel))
            continue
        context = lines[found - 1].strip()[:validate_task_map.MAX_CONTEXT_LEN]
        location = {"lines": {"start": start, "end": end}, "context": context, "context_line": found}
        if "scope" in item:
            location["scope"] = item["scope"]
        issue = {"id": item["id"], "category": item["category"], "severity": item["severity"],
                 "change_type": item["change_type"], "location": location,
                 "current": item["current"], "expected": item["expected"]}
        for key in ("description", "rule_ref", "dependencies"):
            if key in item:
                issue[key] = item[key]
        for key, value in item.items():
            if key not in CONSUMED and key not in issue:
                issue[key] = value
        issue.setdefault("status", "pending")
        by_file.setdefault(rel, []).append(issue)

    if problems:
        return None

    files = [{"file": rel, "issues": by_file[rel]} for rel in sorted(by_file)]
    all_issues = [i for entry in files for i in entry["issues"]]
    sev, eff = {}, {}
    for i in all_issues:
        sev[i["severity"]] = sev.get(i["severity"], 0) + 1
        if "effort" in i:
            eff[i["effort"]] = eff.get(i["effort"], 0) + 1
    meta = dict(meta_in)
    meta.setdefault("schema_version", 2)
    meta["total_issues"] = len(all_issues)
    meta["severity_counts"] = sev
    if eff:
        meta["effort_counts"] = eff
    meta["source"] = [{"file": rel, "sha256": cache[rel][1]} for rel in sorted(by_file)]
    return {"meta": meta, "files": files}


def main(argv=None):
    safe_stdout()
    argv = list(sys.argv[1:] if argv is None else argv)
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    root, out, positional, i = None, None, [], 0
    while i < len(argv):
        a = argv[i]
        if a in ("--root", "--out"):
            i += 1
            if i >= len(argv):
                print("Usage: python taskmap_build.py <sheet.json> [--root DIR] [--out MAP.json]")
                return 2
            if a == "--root":
                root = argv[i]
            else:
                out = argv[i]
        elif a.startswith("--"):
            print("Unknown option %s" % a)
            return 2
        else:
            positional.append(a)
        i += 1
    if len(positional) != 1:
        print("Usage: python taskmap_build.py <sheet.json> [--root DIR] [--out MAP.json]")
        return 2

    sheet_path = positional[0]
    try:
        sheet = _read_json(sheet_path)
    except (OSError, ValueError) as e:
        print("Could not read the sheet: %s" % e)
        return 2
    if not isinstance(sheet, dict):
        print("The sheet must be a JSON object")
        return 2
    if root is None:
        sheet_root = sheet.get("root")
        base = os.path.dirname(os.path.abspath(sheet_path))
        root = os.path.join(base, sheet_root) if isinstance(sheet_root, str) else base

    problems = []
    built = build(sheet, root, problems)
    if built is None:
        print("Could not build the map (%d problem(s)):" % len(problems))
        for p in problems:
            print("  - %s" % p)
        return 1
    report = validate_task_map.check_map(built, root)
    if report.errors:
        print("The built map does not validate (%d problem(s)):" % len(report.errors))
        for p in report.errors:
            print("  - %s" % p)
        return 1

    text = json.dumps(built, indent=2, ensure_ascii=False) + "\n"
    if out:
        with open(out, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        print("Built %d issue(s) in %d file(s) -> %s" % (built["meta"]["total_issues"], len(built["files"]), out))
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
