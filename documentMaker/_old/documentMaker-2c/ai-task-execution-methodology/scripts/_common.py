#!/usr/bin/env python3
"""
Shared helpers for the methodology scripts.  Standard library only, Python 3.8+.

Not a command-line tool: the scripts import it from their own directory.

What lives here, and why
------------------------
* decode_bytes / encode_text   Read a file as text WITHOUT changing it, and write
                               it back with the same encoding, BOM and line endings.
                               (v1 re-wrote every file as UTF-8 with the platform's
                               line endings and crashed on non-UTF-8 files.)
* split_lines                  Split on \\r\\n, \\n or \\r only, so line numbers agree
                               with editors and with the maps this skill produces.
* mask_comments                Blank out comments (keeping every line break and column)
                               so a pattern search ignores them.  Chosen by file
                               extension; it is a documented heuristic, not a parser.
* scan_text                    Line-by-line regex search over the masked text.
* sha256_bytes / sha256_file   Fingerprints used to detect stale line anchors.
"""
import codecs
import hashlib
import re
import sys

__all__ = [
    "BinaryFileError", "DecodedFile", "decode_bytes", "encode_text",
    "split_lines", "line_count", "ext_for_path", "mask_comments", "scan_text",
    "sha256_bytes", "sha256_file", "safe_stdout",
]


class BinaryFileError(ValueError):
    """The file looks binary (it contains NUL bytes) and cannot be handled as text."""


class DecodedFile(object):
    """Text plus what is needed to write it back byte-for-byte compatibly."""

    __slots__ = ("text", "codec", "bom", "notes")

    def __init__(self, text, codec, bom=b"", notes=None):
        self.text = text
        self.codec = codec
        self.bom = bom
        self.notes = notes or []


# ----------------------------------------------------------------- decoding
_DECLARED_CHARSET = [
    re.compile(rb"<meta[^>]+charset\s*=\s*[\"']?\s*([A-Za-z0-9_.:-]+)", re.I),
    re.compile(rb"@charset\s+[\"']([A-Za-z0-9_.:-]+)[\"']", re.I),
    re.compile(rb"<\?xml[^>]+encoding\s*=\s*[\"']([A-Za-z0-9_.:-]+)[\"']", re.I),
    re.compile(rb"coding[:=]\s*([-\w.]+)", re.I),
]


def decode_bytes(data):
    """Decode file bytes to a DecodedFile.  Order: BOM, strict UTF-8, a charset
    the file declares about itself, cp1252, latin-1 (which cannot fail).

    Line endings are never translated: '\\r\\n' stays '\\r\\n'.
    Raises BinaryFileError for files that contain NUL bytes (other than UTF-16).
    """
    notes = []
    if data.startswith(codecs.BOM_UTF8):
        try:
            return DecodedFile(data[3:].decode("utf-8"), "utf-8", codecs.BOM_UTF8, notes)
        except UnicodeDecodeError:
            data = data[3:]
            notes.append("UTF-8 BOM followed by invalid UTF-8; BOM dropped")
    elif data.startswith(codecs.BOM_UTF16_LE) or data.startswith(codecs.BOM_UTF16_BE):
        little = data.startswith(codecs.BOM_UTF16_LE)
        try:
            text = data[2:].decode("utf-16-le" if little else "utf-16-be")
        except UnicodeDecodeError:
            raise BinaryFileError("invalid UTF-16")
        bom = codecs.BOM_UTF16_LE if little else codecs.BOM_UTF16_BE
        return DecodedFile(text, "utf-16-le" if little else "utf-16-be", bom, notes)

    if b"\x00" in data[:8192]:
        raise BinaryFileError("contains NUL bytes")

    try:
        return DecodedFile(data.decode("utf-8"), "utf-8", b"", notes)
    except UnicodeDecodeError:
        pass

    head = data[:4096]
    for rx in _DECLARED_CHARSET:
        m = rx.search(head)
        if not m:
            continue
        name = m.group(1).decode("ascii", "ignore")
        try:
            codec = codecs.lookup(name).name
            text = data.decode(codec)
        except (LookupError, UnicodeDecodeError):
            continue
        notes.append("not valid UTF-8; decoded as the declared charset %s" % name)
        return DecodedFile(text, codec, b"", notes)

    try:
        text = data.decode("cp1252")
        notes.append("not valid UTF-8; decoded as cp1252")
        return DecodedFile(text, "cp1252", b"", notes)
    except UnicodeDecodeError:
        pass
    notes.append("not valid UTF-8 or cp1252; decoded as latin-1 (lossless)")
    return DecodedFile(data.decode("latin-1"), "latin-1", b"", notes)


def encode_text(text, decoded):
    """Inverse of decode_bytes: same codec, same BOM.  May raise UnicodeEncodeError
    when new text contains characters the file's encoding cannot represent."""
    return decoded.bom + text.encode(decoded.codec)


_LINE_BREAK = re.compile(r"\r\n|\n|\r")


def split_lines(text):
    """Split on \\r\\n, \\n and \\r only (not on \\x0b, \\x0c, \\u2028 ...), keeping
    line numbers identical to what editors show.  A trailing newline yields a final
    empty string; use line_count() for the number of real lines."""
    return _LINE_BREAK.split(text)


def line_count(text):
    lines = split_lines(text)
    return len(lines) - 1 if lines and lines[-1] == "" else len(lines)


# ------------------------------------------------------------------- console
def safe_stdout():
    """Make printing never crash: characters the console or pipe encoding cannot show
    (an em dash on a legacy Windows code page, for example) are replaced, not fatal."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass


# --------------------------------------------------------------- fingerprints
def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(path):
    with open(str(path), "rb") as handle:
        return sha256_bytes(handle.read())


# ------------------------------------------------------------ comment masking
_EXT_GROUPS = {
    "css": "css",
    "scss": "scss sass less",
    "cstyle": "js jsx mjs cjs ts tsx java c h cc cpp cxx hpp cs go rs kt kts swift dart scala jsonc json5",
    "html": "html htm xhtml xml svg vue svelte astro",
    "hash": "py pyw rb pl pm r",
    "hashws": "sh bash zsh fish yaml yml toml ini cfg conf env properties dockerfile makefile mk",
    "sql": "sql",
    "md": "md markdown mdx",
    "none-json": "json",
}
_FAMILY_OF_EXT = {}
for _family, _exts in _EXT_GROUPS.items():
    for _e in _exts.split():
        _FAMILY_OF_EXT[_e] = _family

_FAMILY_LABEL = {
    "css": "css (/* */)",
    "scss": "scss/less (// and /* */)",
    "cstyle": "c-style (// and /* */; strings and template literals respected)",
    "html": "html (<!-- -->; embedded <style> as css, <script> as js)",
    "hash": "hash (# comments; python-style strings)",
    "hashws": "hash (# after whitespace; quoted strings respected)",
    "sql": "sql (-- and /* */)",
    "md": "markdown (<!-- --> only)",
}


def ext_for_path(path):
    """Extension key used to pick a masking family: the lowercase suffix without
    the dot, or the lowercase file name for Makefile / Dockerfile."""
    name = str(path).replace("\\", "/").rsplit("/", 1)[-1].lower()
    if "." in name.lstrip("."):
        return name.rsplit(".", 1)[-1]
    return name.lstrip(".")


def _blank_keep_breaks(s):
    return re.sub(r"[^\r\n]", " ", s)


def _scan(text, line=(), block=None, quotes="'\"", triple=False, backtick=False,
          ws_before_line=False, url_guard=False):
    """Blank out comments in text while stepping over string literals.

    Comment characters become spaces; line breaks and every other column are
    untouched, so positions in the masked text equal positions in the original.
    Known limits (heuristic, not a parser): regex literals in JavaScript and
    apostrophes inside plain prose in YAML/shell can confuse the string tracking.
    """
    n = len(text)
    out = []
    last = 0
    i = 0
    while i < n:
        c = text[i]
        if block is not None and text.startswith(block[0], i):
            j = text.find(block[1], i + len(block[0]))
            j = n if j < 0 else j + len(block[1])
            out.append(text[last:i])
            out.append(_blank_keep_breaks(text[i:j]))
            last = i = j
            continue
        if line:
            marker = None
            for candidate in line:
                if text.startswith(candidate, i):
                    marker = candidate
                    break
            if marker is not None:
                ok = True
                if ws_before_line and i > 0 and text[i - 1] not in " \t\r\n":
                    ok = False
                if url_guard and i > 0 and text[i - 1] == ":":
                    ok = False
                if ok:
                    j = i
                    while j < n and text[j] not in "\r\n":
                        j += 1
                    out.append(text[last:i])
                    out.append(_blank_keep_breaks(text[i:j]))
                    last = i = j
                    continue
        if triple and (text.startswith('"""', i) or text.startswith("'''", i)):
            q = text[i:i + 3]
            j = text.find(q, i + 3)
            i = n if j < 0 else j + 3
            continue
        if c in quotes:
            j = i + 1
            while j < n and text[j] != c and text[j] not in "\r\n":
                j += 2 if text[j] == "\\" else 1
            i = j + 1 if (j < n and text[j] == c) else min(j, n)
            continue
        if backtick and c == "`":
            j = i + 1
            while j < n and text[j] != "`":
                j += 2 if text[j] == "\\" else 1
            i = min(j + 1, n)
            continue
        i += 1
    out.append(text[last:])
    return "".join(out)


_HTML_REGION = re.compile(r"(<(style|script)\b([^>]*)>)(.*?)(</\2\s*>)", re.I | re.S)
_HTML_COMMENT = re.compile(r"<!--.*?(?:-->|\Z)", re.S)
_JS_TYPES = ("module", "text/babel", "text/jsx")


def _mask_html_comments(s):
    return _HTML_COMMENT.sub(lambda m: _blank_keep_breaks(m.group(0)), s)


def _mask_html(text):
    pieces = []
    pos = 0
    for m in _HTML_REGION.finditer(text):
        pieces.append(_mask_html_comments(text[pos:m.start(4)]))
        content = m.group(4)
        if m.group(2).lower() == "style":
            pieces.append(_scan(content, block=("/*", "*/")))
        else:
            t = re.search(r"""type\s*=\s*["']?([^"'\s>]+)""", m.group(3), re.I)
            kind = t.group(1).lower() if t else ""
            if kind and "javascript" not in kind and kind not in _JS_TYPES:
                pieces.append(content)      # json, ld+json, importmap, templates: no comments to mask
            else:
                pieces.append(_scan(content, line=("//",), block=("/*", "*/"), backtick=True))
        pos = m.end(4)
    pieces.append(_mask_html_comments(text[pos:]))
    return "".join(pieces)


def mask_comments(text, ext):
    """Return (masked_text, mode) where mode says what was done.

    Unknown extensions are NOT masked, and the mode string says so, so a report can
    warn that comment lines may show up as false positives."""
    family = _FAMILY_OF_EXT.get(ext)
    if family == "css":
        return _scan(text, block=("/*", "*/")), _FAMILY_LABEL[family]
    if family == "scss":
        return _scan(text, line=("//",), block=("/*", "*/"), url_guard=True), _FAMILY_LABEL[family]
    if family == "cstyle":
        return _scan(text, line=("//",), block=("/*", "*/"), backtick=True), _FAMILY_LABEL[family]
    if family == "html":
        return _mask_html(text), _FAMILY_LABEL[family]
    if family == "hash":
        return _scan(text, line=("#",), triple=True), _FAMILY_LABEL[family]
    if family == "hashws":
        return _scan(text, line=("#",), ws_before_line=True), _FAMILY_LABEL[family]
    if family == "sql":
        return _scan(text, line=("--",), block=("/*", "*/")), _FAMILY_LABEL[family]
    if family == "md":
        return _mask_html_comments(text), _FAMILY_LABEL[family]
    if family == "none-json":
        return text, "none (json has no comments)"
    return text, "none (unknown extension %r: comments are NOT masked)" % ("." + ext if ext else "")


def scan_text(text, ext, patterns, include_comments=False):
    """Search text line by line for compiled regex patterns.

    Returns (hits, mode, original_lines) where hits is a list of
    (line_number, original_line_text, pattern_source).  Comments are blanked first
    unless include_comments is true.  One hit per line (the first matching pattern).
    """
    if include_comments:
        masked, mode = text, "comments included (no masking)"
    else:
        masked, mode = mask_comments(text, ext)
    original = split_lines(text)
    masked_lines = split_lines(masked)
    hits = []
    for number, line in enumerate(masked_lines, start=1):
        for rx in patterns:
            if rx.search(line):
                hits.append((number, original[number - 1], rx.pattern))
                break
    return hits, mode, original
