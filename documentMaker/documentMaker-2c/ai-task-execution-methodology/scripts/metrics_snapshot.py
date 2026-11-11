#!/usr/bin/env python3
"""
Phase 3.5 / Phase 5 helper: record "before" numbers, later compare them with "after".

The "before" snapshot is taken in Phase 3.5, BEFORE any edit, so the final report's
before/after table is measured, not remembered.

Usage:
    python metrics_snapshot.py snapshot <root> [--out before.json]
           [--glob GLOB ...] [--exclude-dir NAME ...] [--pattern REGEX ...]
           [--include-comments] [--map TASK_MAP.json] [--cmd "COMMAND" ...]
    python metrics_snapshot.py compare <before.json> <after.json> [--json]

A snapshot records, for every file under <root> (skipping .git, node_modules,
__pycache__, .methodology-backup, venvs and any --exclude-dir): size, line count,
sha256 and detected encoding (binary files: size and sha256 only); for every
--pattern: the number of matching lines per file (comments are masked exactly as in
find_residual_patterns.py); from --map: issue counts by severity and status; for every
--cmd: exit code, a hash of the combined output and its first lines (run in <root>).
--glob limits the files (matched against the relative path or the file name).
Keep snapshots OUTSIDE <root>: a snapshot stored inside it shows up as a file (and its
text may match your patterns) in the next snapshot.  The file named by --out is skipped.

Exit codes:  0 ok   2 usage error / unreadable input
"""
import argparse
import datetime
import fnmatch
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import (BinaryFileError, decode_bytes, ext_for_path, line_count,  # noqa: E402
                     safe_stdout, scan_text, sha256_bytes)

DEFAULT_EXCLUDE_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__",
                        ".methodology-backup", ".venv", "venv"}


def take_snapshot(root, globs=None, exclude_dirs=None, patterns=None, map_path=None,
                  commands=None, include_comments=False, skip_paths=None):
    root = os.path.abspath(root)
    skip = set(os.path.abspath(p) for p in (skip_paths or []))
    excluded = set(DEFAULT_EXCLUDE_DIRS) | set(exclude_dirs or [])
    files, texts = {}, []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in excluded)
        for name in sorted(filenames):
            full = os.path.join(dirpath, name)
            if os.path.abspath(full) in skip:
                continue
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            if globs and not any(fnmatch.fnmatch(rel, g) or fnmatch.fnmatch(name, g) for g in globs):
                continue
            try:
                with open(full, "rb") as handle:
                    raw = handle.read()
            except OSError:
                continue
            info = {"bytes": len(raw), "sha256": sha256_bytes(raw)}
            try:
                decoded = decode_bytes(raw)
                info["lines"] = line_count(decoded.text)
                info["encoding"] = decoded.codec
                texts.append((rel, decoded.text))
            except BinaryFileError:
                info["binary"] = True
            files[rel] = info

    pattern_data = {}
    for pat in patterns or []:
        rx = re.compile(pat)
        by_file, total = {}, 0
        for rel, text in texts:
            hits, _, _ = scan_text(text, ext_for_path(rel), [rx], include_comments)
            if hits:
                by_file[rel] = len(hits)
                total += len(hits)
        pattern_data[pat] = {"total": total, "by_file": by_file}

    issues = None
    if map_path:
        with open(map_path, "rb") as handle:
            data = json.loads(decode_bytes(handle.read()).text)
        sev, status, n = {}, {}, 0
        for entry in data.get("files", []):
            for issue in entry.get("issues", []):
                if isinstance(issue, dict):
                    n += 1
                    sev[str(issue.get("severity"))] = sev.get(str(issue.get("severity")), 0) + 1
                    status[str(issue.get("status"))] = status.get(str(issue.get("status")), 0) + 1
        issues = {"total": n, "by_severity": sev, "by_status": status}

    command_data = []
    for cmd in commands or []:
        try:
            proc = subprocess.run(cmd, shell=True, cwd=root, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT, timeout=300)
            out = proc.stdout
            command_data.append({"cmd": cmd, "returncode": proc.returncode,
                                 "output_sha256": sha256_bytes(out),
                                 "output_head": out.decode("utf-8", "replace").splitlines()[:20]})
        except subprocess.TimeoutExpired:
            command_data.append({"cmd": cmd, "returncode": None, "output_sha256": None,
                                 "output_head": ["<timed out after 300 s>"]})

    return {"schema": 1, "root": root,
            "created": datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "files": files,
            "totals": {"files": len(files), "text_files": len(texts),
                       "lines": sum(f.get("lines", 0) for f in files.values()),
                       "bytes": sum(f["bytes"] for f in files.values())},
            "patterns": pattern_data, "issues": issues, "commands": command_data}


def compare(before, after):
    """Return the deltas between two snapshots (plain dict)."""
    bf, af = before.get("files", {}), after.get("files", {})
    added = sorted(set(af) - set(bf))
    removed = sorted(set(bf) - set(af))
    changed = sorted(k for k in set(bf) & set(af) if bf[k].get("sha256") != af[k].get("sha256"))
    bt, at = before.get("totals", {}), after.get("totals", {})
    pats = {}
    for pat in sorted(set(before.get("patterns", {})) | set(after.get("patterns", {}))):
        a = before.get("patterns", {}).get(pat, {}).get("total")
        b = after.get("patterns", {}).get(pat, {}).get("total")
        pats[pat] = {"before": a, "after": b, "delta": (b - a) if isinstance(a, int) and isinstance(b, int) else None}
    iss = {}
    for key in ("by_severity", "by_status"):
        bi = (before.get("issues") or {}).get(key, {})
        ai = (after.get("issues") or {}).get(key, {})
        iss[key] = dict((k, {"before": bi.get(k, 0), "after": ai.get(k, 0)}) for k in sorted(set(bi) | set(ai)))
    cmds = []
    bc = dict((c["cmd"], c) for c in before.get("commands", []))
    ac = dict((c["cmd"], c) for c in after.get("commands", []))
    for cmd in sorted(set(bc) | set(ac)):
        b, a = bc.get(cmd), ac.get(cmd)
        cmds.append({"cmd": cmd, "before_rc": b and b["returncode"], "after_rc": a and a["returncode"],
                     "output_changed": bool(b and a and b["output_sha256"] != a["output_sha256"])})
    return {"files": {"before": bt.get("files"), "after": at.get("files"),
                      "added": added, "removed": removed, "changed": changed},
            "lines": {"before": bt.get("lines"), "after": at.get("lines"),
                      "delta": (at.get("lines", 0) - bt.get("lines", 0))},
            "bytes": {"before": bt.get("bytes"), "after": at.get("bytes"),
                      "delta": (at.get("bytes", 0) - bt.get("bytes", 0))},
            "patterns": pats, "issues": iss, "commands": cmds}


def _render(delta):
    f = delta["files"]
    lines = ["Files: %s -> %s  (added %d, removed %d, changed %d)" % (
        f["before"], f["after"], len(f["added"]), len(f["removed"]), len(f["changed"])),
        "Lines: %s -> %s  (%+d)" % (delta["lines"]["before"], delta["lines"]["after"], delta["lines"]["delta"]),
        "Bytes: %s -> %s  (%+d)" % (delta["bytes"]["before"], delta["bytes"]["after"], delta["bytes"]["delta"])]
    for name, label in (("added", "Added"), ("removed", "Removed"), ("changed", "Changed")):
        if f[name]:
            lines.append("%s: %s" % (label, ", ".join(f[name][:12]) + (" ..." if len(f[name]) > 12 else "")))
    if delta["patterns"]:
        lines.append("Pattern hits:")
        for pat, d in delta["patterns"].items():
            lines.append("  %-40s %s -> %s" % (pat, d["before"], d["after"]))
    for key, label in (("by_status", "Issues by status"), ("by_severity", "Issues by severity")):
        if delta["issues"][key]:
            lines.append("%s: %s" % (label, ", ".join("%s %d->%d" % (k, v["before"], v["after"])
                                                       for k, v in delta["issues"][key].items())))
    for c in delta["commands"]:
        lines.append("Command %r: exit %s -> %s, output %s" % (
            c["cmd"], c["before_rc"], c["after_rc"], "CHANGED" if c["output_changed"] else "unchanged"))
    return "\n".join(lines) + "\n"


def _read_snapshot(path):
    with open(path, "rb") as handle:
        return json.loads(decode_bytes(handle.read()).text)


def main(argv=None):
    safe_stdout()
    parser = argparse.ArgumentParser(prog="metrics_snapshot.py", description=__doc__.split("Usage:")[0].strip())
    sub = parser.add_subparsers(dest="command")
    s = sub.add_parser("snapshot", help="record the current numbers")
    s.add_argument("root")
    s.add_argument("--out")
    s.add_argument("--glob", action="append", default=[])
    s.add_argument("--exclude-dir", action="append", default=[])
    s.add_argument("--pattern", action="append", default=[])
    s.add_argument("--include-comments", action="store_true")
    s.add_argument("--map")
    s.add_argument("--cmd", action="append", default=[])
    c = sub.add_parser("compare", help="compare two snapshots")
    c.add_argument("before")
    c.add_argument("after")
    c.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 2
    try:
        if args.command == "snapshot":
            snap = take_snapshot(args.root, args.glob, args.exclude_dir, args.pattern, args.map,
                                 args.cmd, args.include_comments,
                                 skip_paths=[args.out] if args.out else None)
            text = json.dumps(snap, indent=2, ensure_ascii=False) + "\n"
            if args.out:
                with open(args.out, "w", encoding="utf-8", newline="\n") as handle:
                    handle.write(text)
                t = snap["totals"]
                print("Snapshot: %d file(s), %d line(s) -> %s" % (t["files"], t["lines"], args.out))
            else:
                sys.stdout.write(text)
            return 0
        delta = compare(_read_snapshot(args.before), _read_snapshot(args.after))
        if args.json:
            print(json.dumps(delta, indent=2, ensure_ascii=False))
        else:
            sys.stdout.write(_render(delta))
        return 0
    except (OSError, ValueError, re.error) as e:
        print("Error: %s" % e)
        return 2


if __name__ == "__main__":
    sys.exit(main())
