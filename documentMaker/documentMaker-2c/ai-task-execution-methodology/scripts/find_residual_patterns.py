#!/usr/bin/env python3
"""
Phase 5 automated validation: search a set of files for residual violation
patterns, ignoring comments (see SKILL.md, "Phase 5").

Usage:
    python find_residual_patterns.py [options] <pattern> [<pattern> ...] -- <file> [<file> ...]

Patterns are regular expressions matched against one line at a time.

Comments are masked by FILE TYPE before searching (v1 skipped lines that merely
started with '#', '//', '*' ..., which hid real CSS such as '#header {' and '* {'
and reported lines inside /* ... */ blocks):
    .css                 /* */
    .scss .sass .less    // and /* */
    .js .ts .jsx .tsx .java .c .cpp .cs .go .rs ...   // and /* */ (strings respected)
    .html .htm .xml .svg .vue ...    <!-- -->, plus the CSS inside <style> and the
                                     JS inside <script> (JSON / template scripts are left alone)
    .py .rb .r           # (strings and docstrings respected)
    .sh .yaml .toml .ini # after whitespace
    .sql                 -- and /* */
    .md                  <!-- --> only
    other extensions     NOT masked - the output says so
This is a heuristic, not a parser: JavaScript regex literals and apostrophes in
plain prose can fool it.  Anything surprising deserves a look by eye (Phase 5's
semantic check).

Options (before the "--" separator, mixed with the patterns):
    --include-comments    search comments too (no masking)
    --exceptions FILE     JSON list of legal exceptions.  Each entry needs a
                          "reason" and at least one of "pattern" (the pattern text
                          exactly as given here), "file" (a glob, matched against the
                          path or the file name) or "line_regex".  Hits that match an
                          entry are listed as LEGAL and do not count as violations.
    --json                print one JSON object instead of text

Exit codes:  0 clean (or only legal exceptions)  1 violations or unreadable files
             2 usage error / bad pattern / bad exceptions file
Files that look binary are skipped and listed; they do not change the exit code.
"""
import fnmatch
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import BinaryFileError, decode_bytes, ext_for_path, safe_stdout, scan_text  # noqa: E402

USAGE = ("Usage: python find_residual_patterns.py [--include-comments] [--exceptions FILE] "
         "[--json] <pattern> [...] -- <file> [...]")


def scan_file(path, patterns, include_comments=False):
    """Search one file.  `patterns` are compiled regexes.

    Returns a dict: path, hits [(line, text, pattern)], mode, notes, skipped, error.
    """
    result = {"path": str(path), "hits": [], "mode": None, "notes": [], "skipped": None, "error": None}
    try:
        with open(str(path), "rb") as handle:
            data = handle.read()
    except OSError as e:
        result["error"] = "could not read file: %s" % e
        return result
    try:
        decoded = decode_bytes(data)
    except BinaryFileError as e:
        result["skipped"] = "binary file (%s)" % e
        return result
    result["notes"] = list(decoded.notes)
    hits, mode, _ = scan_text(decoded.text, ext_for_path(path), patterns, include_comments)
    result["hits"] = hits
    result["mode"] = mode
    return result


def find_residual(path, patterns):
    """v1-compatible API: list of (line_number, line_text) for non-comment matches.
    `patterns` may be strings or compiled regexes.  An unreadable file yields one
    (0, '<could not read file: ...>') entry, as in v1."""
    compiled = [p if hasattr(p, "search") else re.compile(p) for p in patterns]
    r = scan_file(path, compiled)
    if r["error"]:
        return [(0, "<%s>" % r["error"])]
    return [(n, text) for n, text, _ in r["hits"]]


def load_exceptions(path):
    """Read and validate the exceptions file.  Raises ValueError with a clear message."""
    try:
        raw = decode_bytes(open(path, "rb").read()).text
        data = json.loads(raw)
    except (OSError, ValueError) as e:
        raise ValueError("could not read exceptions file: %s" % e)
    if not isinstance(data, list):
        raise ValueError("exceptions file must contain a JSON list")
    entries = []
    for i, item in enumerate(data):
        where = "exceptions[%d]" % i
        if not isinstance(item, dict):
            raise ValueError("%s is not an object" % where)
        reason = item.get("reason")
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError("%s needs a non-empty \"reason\"" % where)
        if not any(isinstance(item.get(k), str) and item.get(k) for k in ("pattern", "file", "line_regex")):
            raise ValueError("%s needs at least one of \"pattern\", \"file\", \"line_regex\" "
                             "(an entry with only a reason would exempt everything)" % where)
        entry = {"reason": reason, "pattern": item.get("pattern"), "file": item.get("file"),
                 "line_rx": None}
        if item.get("line_regex"):
            try:
                entry["line_rx"] = re.compile(item["line_regex"])
            except re.error as e:
                raise ValueError("%s: bad line_regex: %s" % (where, e))
        entries.append(entry)
    return entries


def legal_reason(entries, path, text, pattern):
    """Return the reason of the first exception that covers this hit, else None."""
    norm = path.replace("\\", "/")
    base = norm.rsplit("/", 1)[-1]
    for e in entries:
        if e["pattern"] and e["pattern"] != pattern:
            continue
        if e["file"] and not (fnmatch.fnmatch(norm, e["file"]) or fnmatch.fnmatch(base, e["file"])):
            continue
        if e["line_rx"] is not None and not e["line_rx"].search(text):
            continue
        return e["reason"]
    return None


def _parse(argv):
    include_comments, as_json, exceptions = False, False, None
    if "--" not in argv:
        return None
    sep = argv.index("--")
    head, files = argv[:sep], argv[sep + 1:]
    patterns = []
    i = 0
    while i < len(head):
        tok = head[i]
        if tok == "--include-comments":
            include_comments = True
        elif tok == "--json":
            as_json = True
        elif tok == "--exceptions":
            i += 1
            if i >= len(head):
                return None
            exceptions = head[i]
        else:
            patterns.append(tok)
        i += 1
    if not patterns or not files:
        return None
    return patterns, files, include_comments, as_json, exceptions


def main(argv=None):
    safe_stdout()
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    parsed = _parse(argv)
    if parsed is None:
        print(USAGE)
        return 2
    pattern_texts, files, include_comments, as_json, exceptions_path = parsed

    compiled = []
    for p in pattern_texts:
        try:
            compiled.append(re.compile(p))
        except re.error as e:
            print("Bad pattern %r: %s" % (p, e))
            return 2
    entries = []
    if exceptions_path:
        try:
            entries = load_exceptions(exceptions_path)
        except ValueError as e:
            print(str(e))
            return 2

    violations, legal, skipped, errors, masking, notes = [], [], [], [], {}, {}
    for path in files:
        r = scan_file(path, compiled, include_comments)
        if r["error"]:
            errors.append({"file": path, "error": r["error"]})
            continue
        if r["skipped"]:
            skipped.append({"file": path, "reason": r["skipped"]})
            continue
        masking[path] = r["mode"]
        if r["notes"]:
            notes[path] = r["notes"]
        for line, text, pattern in r["hits"]:
            reason = legal_reason(entries, path, text, pattern)
            row = {"file": path, "line": line, "text": text.rstrip("\r\n"), "pattern": pattern}
            if reason is None:
                violations.append(row)
            else:
                row["reason"] = reason
                legal.append(row)

    clean = not violations and not errors
    if as_json:
        print(json.dumps({"clean": clean, "patterns": pattern_texts, "files": len(files),
                          "violations": violations, "legal": legal, "skipped": skipped,
                          "errors": errors, "masking": masking, "notes": notes},
                         indent=2, ensure_ascii=False))
        return 0 if clean else 1

    shown = set()
    for row in violations:
        if row["file"] not in shown:
            print("%s:" % row["file"])
            shown.add(row["file"])
        print("  %d: %s" % (row["line"], row["text"]))
    for e in errors:
        print("%s:" % e["file"])
        print("  0: <%s>" % e["error"])
    if legal:
        print("\nLegal exceptions (listed, not counted):")
        for row in legal:
            print("  %s:%d: %s   [reason: %s]" % (row["file"], row["line"], row["text"], row["reason"]))
    for s in skipped:
        print("Skipped %s: %s" % (s["file"], s["reason"]))
    unmasked = sorted(p for p, m in masking.items() if m.startswith("none (unknown"))
    for p in unmasked:
        print("Note: %s has an unknown extension - comments are NOT masked, so comment lines may match." % p)
    for p, ns in sorted(notes.items()):
        for n in ns:
            print("Note: %s: %s" % (p, n))
    if masking:
        modes = {}
        for m in masking.values():
            modes[m] = modes.get(m, 0) + 1
        print("Masking: " + "; ".join("%s x%d" % (m, c) for m, c in sorted(modes.items())))

    total = len(violations) + len(errors)
    if total == 0:
        extra = " (%d legal exception(s) listed above)" % len(legal) if legal else ""
        print("Clean: 0 matches across %d file(s) for %d pattern(s) (comments excluded).%s"
              % (len(files), len(pattern_texts), extra))
        return 0
    print("\n%d residual match(es) found — review each one: some may be legal exceptions "
          "(Phase 5's semantic check)." % total)
    return 1


if __name__ == "__main__":
    sys.exit(main())
