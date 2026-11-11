#!/usr/bin/env python3
"""
Phase 4 ("Order of replacements") + Working with Large Files ("batch replace"):
apply a dictionary of string replacements to one or more files safely.

* Longest keys first, so a short key never eats a substring of a longer one.
* ONE regex pass per file.  Text produced by a replacement is never scanned again,
  so swapping two names (a -> b, b -> a) works, and counts describe the ORIGINAL text.
  (v1 ran one str.replace per key, which re-scanned earlier output and corrupted text.)
* Files are written back exactly as they were read: same encoding, same BOM, same
  line endings.  Binary files and files whose encoding cannot hold the new text are
  skipped and reported, never half-written.
* --dry-run shows a unified diff and writes nothing.  Otherwise the original is
  copied to .methodology-backup/ first (use --no-backup to turn that off).

Usage:
    python safe_replace.py [options] <replacements.json> <file> [<file> ...]

replacements.json is a flat JSON object {"old": "new", ...} (a list of
["old", "new"] pairs is accepted too).  Keys are matched literally, not as regexes.

Options:
    --dry-run          show what would change; write nothing, make no backups
    --no-backup        do not copy originals to the backup directory
    --backup-dir DIR   backup location (default: .methodology-backup in the cwd)
    --word-boundary    only match a key that is not glued to a word character
    --json             print one JSON summary instead of text lines

Exit codes:
    0  done
    1  a key matched in NONE of the files (stale or mistyped pattern - check it)
    2  usage error, or the replacements file is unreadable / invalid
    3  some files were skipped or failed (binary, unreadable, cannot encode)
"""
import argparse
import difflib
import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import BinaryFileError, decode_bytes, encode_text, safe_stdout  # noqa: E402

DEFAULT_BACKUP_DIR = ".methodology-backup"
MAX_DIFF_LINES = 400


def order_replacements(pairs):
    """Sort (old, new) pairs from the longest 'old' to the shortest, so more
    specific patterns win over their own substrings.  See SKILL.md, Phase 4,
    principle 4."""
    return sorted(pairs, key=lambda pair: len(pair[0]), reverse=True)


def apply_replacements(text, pairs, word_boundary=False):
    """Apply all (old, new) pairs to text in ONE pass.

    Returns (new_text, counts); counts maps every old key to the number of times it
    matched in the original text (0 for keys that never matched).
    """
    mapping = {}
    for old, new in pairs:
        if old == "":
            raise ValueError("a replacement key must not be empty")
        mapping[old] = new
    counts = {old: 0 for old in mapping}
    if not mapping:
        return text, counts

    parts = []
    for old, _ in order_replacements(list(mapping.items())):
        part = re.escape(old)
        if word_boundary:
            if re.match(r"\w", old[0]):
                part = r"(?<![A-Za-z0-9_])" + part
            if re.match(r"\w", old[-1]):
                part = part + r"(?![A-Za-z0-9_])"
        parts.append(part)
    pattern = re.compile("|".join(parts))

    def substitute(match):
        key = match.group(0)
        counts[key] += 1
        return mapping[key]

    return pattern.sub(substitute, text), counts


def load_replacements(path):
    """Read the replacements file.  Returns a list of (old, new) pairs."""
    raw = decode_bytes(Path(path).read_bytes()).text
    data = json.loads(raw)
    if isinstance(data, dict):
        pairs = list(data.items())
    elif isinstance(data, list):
        pairs = []
        for item in data:
            if not (isinstance(item, (list, tuple)) and len(item) == 2):
                raise ValueError("list entries must be [old, new] pairs")
            pairs.append((item[0], item[1]))
    else:
        raise ValueError("expected a JSON object {old: new} or a list of [old, new] pairs")
    for old, new in pairs:
        if not isinstance(old, str) or not isinstance(new, str):
            raise ValueError("keys and values must be strings: %r -> %r" % (old, new))
        if old == "":
            raise ValueError("a replacement key must not be empty")
    return pairs


def _backup_path(path, backup_dir):
    """Where the original of `path` is stored.  Never overwrites an older backup."""
    path = Path(path).resolve()
    try:
        rel = path.relative_to(Path.cwd().resolve())
    except ValueError:
        rel = Path(str(path).replace(":", "").replace("\\", "/").lstrip("/"))
    target = Path(backup_dir) / rel
    candidate, n = target, 0
    while candidate.exists():
        n += 1
        candidate = target.with_name(target.name + "." + str(n))
    return candidate


def _diff(old_text, new_text, name):
    lines = list(difflib.unified_diff(
        old_text.splitlines(True), new_text.splitlines(True),
        fromfile="a/" + name, tofile="b/" + name))
    if len(lines) > MAX_DIFF_LINES:
        extra = len(lines) - MAX_DIFF_LINES
        lines = lines[:MAX_DIFF_LINES] + ["... (%d more diff lines)\n" % extra]
    return "".join(l if l.endswith("\n") else l + "\n" for l in lines)


def process_file(file_path, pairs, dry_run=False, backup=True, backup_dir=DEFAULT_BACKUP_DIR,
                 word_boundary=False):
    """Process one file.  Returns a result dict (never raises for per-file problems)."""
    path = Path(file_path)
    result = {"file": str(file_path), "status": "", "total": 0, "counts": {}, "zero_hits": [],
              "encoding": None, "notes": [], "backup": None, "diff": ""}
    try:
        data = path.read_bytes()
    except OSError as e:
        result.update(status="unreadable", error=str(e))
        return result
    try:
        decoded = decode_bytes(data)
    except BinaryFileError as e:
        result.update(status="skipped-binary", error=str(e))
        return result

    result["encoding"] = decoded.codec
    result["notes"] = list(decoded.notes)
    new_text, counts = apply_replacements(decoded.text, pairs, word_boundary)
    result["counts"] = counts
    result["total"] = sum(counts.values())
    result["zero_hits"] = [old for old, n in counts.items() if n == 0]

    if new_text == decoded.text:
        result["status"] = "unchanged"
        return result
    try:
        new_bytes = encode_text(new_text, decoded)
    except UnicodeEncodeError as e:
        result.update(status="skipped-unencodable",
                      error="the new text cannot be written in %s (%s)" % (decoded.codec, e.reason))
        return result

    if dry_run:
        result["status"] = "would-change"
        result["diff"] = _diff(decoded.text, new_text, str(file_path))
        return result

    try:
        if backup:
            target = _backup_path(path, backup_dir)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(str(path), str(target))
            result["backup"] = str(target)
        tmp = path.with_name(path.name + ".amtk-tmp")
        tmp.write_bytes(new_bytes)
        try:
            shutil.copymode(str(path), str(tmp))
        except OSError:
            pass
        os.replace(str(tmp), str(path))
    except OSError as e:
        result.update(status="failed", error=str(e))
        return result
    result["status"] = "changed"
    return result


def _build_parser():
    p = argparse.ArgumentParser(
        prog="safe_replace.py", add_help=True,
        description="Apply a {old: new} dictionary to files in one pass, longest key first.")
    p.add_argument("replacements", help="JSON file: {\"old\": \"new\", ...}")
    p.add_argument("files", nargs="+", help="files to process")
    p.add_argument("--dry-run", action="store_true", help="show a diff, write nothing")
    p.add_argument("--no-backup", action="store_true", help="do not keep a copy of the original")
    p.add_argument("--backup-dir", default=DEFAULT_BACKUP_DIR, help="backup directory")
    p.add_argument("--word-boundary", action="store_true",
                   help="match a key only when it is not glued to a word character")
    p.add_argument("--json", action="store_true", help="print a JSON summary")
    return p


def main(argv=None):
    safe_stdout()
    args = _build_parser().parse_args(argv)  # exits with code 2 on usage errors
    try:
        pairs = load_replacements(args.replacements)
    except (OSError, ValueError) as e:       # JSONDecodeError is a ValueError
        print("Could not read replacements file: %s" % e)
        return 2

    results = [process_file(f, pairs, dry_run=args.dry_run, backup=not args.no_backup,
                            backup_dir=args.backup_dir, word_boundary=args.word_boundary)
               for f in args.files]

    processed = [r for r in results if r["status"] in ("changed", "unchanged", "would-change")]
    never_matched = []
    if processed:
        for old, _ in pairs:
            if all(r["counts"].get(old, 0) == 0 for r in processed):
                never_matched.append(old)
    problems = [r for r in results if r["status"] not in ("changed", "unchanged", "would-change")]

    if args.json:
        print(json.dumps({"dry_run": args.dry_run, "files": results,
                          "never_matched": never_matched}, indent=2, ensure_ascii=False))
    else:
        for r in results:
            name = r["file"]
            if r["status"] == "unreadable":
                print("%s: could not read (%s)" % (name, r.get("error")))
            elif r["status"].startswith("skipped") or r["status"] == "failed":
                print("%s: %s (%s)" % (name, r["status"].replace("-", " "), r.get("error")))
            else:
                verb = "would be applied (dry run)" if args.dry_run else "applied"
                print("%s: %d replacement(s) %s" % (name, r["total"], verb))
                for note in r["notes"]:
                    print("  note: %s" % note)
                if r["zero_hits"]:
                    print("  0 matches for %d pattern(s) — check these are still needed:" % len(r["zero_hits"]))
                    for old in r["zero_hits"]:
                        print("    - %r" % old)
                if r["backup"]:
                    print("  backup: %s" % r["backup"])
                if r["diff"]:
                    sys.stdout.write(r["diff"])
        if never_matched:
            print("\nNo match in ANY file for %d key(s): %s" % (
                len(never_matched), ", ".join(repr(k) for k in never_matched)))

    if problems:
        return 3
    if never_matched:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
