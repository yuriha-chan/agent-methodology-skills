#!/usr/bin/env python3
"""Check that quotes in a survey's evidence.json appear verbatim in sources/."""

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path, PureWindowsPath

CONTEXT_LINES = 6

MINUS = ("-", "\u2212", "\uff0d", "\u2013")
SIGNED_NUMBER = re.compile(r"[.．]?\d")
WORD_CHAR = re.compile(
    r"[A-Za-z0-9０-９Ａ-Ｚａ-ｚ%％°\u00c0-\u00d6\u00d8-\u00f6\u00f8-\u024f"
    r"\u1e00-\u1eff\u0370-\u03ff\u0400-\u04ff]"
)
ELLIPSIS = "\u2026"


def norm(s: str) -> str:
    s = unicodedata.normalize("NFC", s)
    s = re.sub(r"(?m)^\s*(?:\*|-(?!\s*[.．]?\d))\s+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def _in_order(pieces: list[str], region: str) -> bool:
    signed = [bool(SIGNED_NUMBER.match(p)) for p in pieces]
    pos = 0
    for piece, number in zip(pieces, signed):
        at = region.find(piece, pos)
        while at >= 0 and number and _after_minus(region, at):
            at = region.find(piece, at + 1)
        if at < 0:
            return False
        pos = at + len(piece)
    return True


def _after_minus(region: str, at: int) -> bool:
    head = region[:at].rstrip()
    if not head.endswith(MINUS):
        return False
    if head.endswith("\u2013") and len(head) != at:
        return False
    return not WORD_CHAR.fullmatch(head[-2:-1] or " ")


def _quote_fields(quote) -> tuple[str, int, int, str] | None:
    if not isinstance(quote, dict):
        return None
    file = quote.get("file")
    text = quote.get("text")
    first = quote.get("line")
    last = quote.get("end")
    if not isinstance(file, str) or not isinstance(text, str):
        return None
    if type(first) is not int:
        return None
    if last is None:
        last = first
    elif type(last) is not int:
        return None
    return file, first, last, text


def verify(src_dir: Path, quote: dict) -> tuple[bool, list[str], int, int]:
    """Match within a two-line tolerance; return fidelity result and source context.

    A match does not establish that the quotation supports the associated claim.
    """
    fields = _quote_fields(quote)
    if fields is None:
        return False, [], 0, 0
    file, first, last, text = fields

    relative = Path(file)
    if relative.is_absolute() or PureWindowsPath(file).is_absolute() or ".." in relative.parts:
        return False, [], 0, 0
    try:
        root = src_dir.resolve()
        topic = src_dir.parent.resolve()
        path = (src_dir / relative).resolve()
    except (OSError, RuntimeError, ValueError):
        return False, [], 0, 0
    if root == topic or not root.is_relative_to(topic):
        return False, [], 0, 0
    if not path.is_relative_to(root) or not path.is_file():
        return False, [], 0, 0
    try:
        # Citation indices count literal newlines after universal-newline input.
        # splitlines() also counts PDF form feeds and would shift those indices.
        lines = path.read_text(encoding="utf-8", errors="replace").split("\n")
    except (OSError, ValueError):
        return False, [], 0, 0
    if not 1 <= first <= last <= len(lines):
        return False, [], 0, 0

    start = max(1, first - 2)
    end = min(len(lines), last + 2)
    window = lines[start - 1:end]
    regions = [norm(" ".join(window))]
    if path.suffix.lower() == ".md":
        regions.append(norm("\n".join(window)))
    pieces = [norm(p) for p in text.split(ELLIPSIS) if norm(p)]
    ok = bool(pieces) and any(_in_order(pieces, region) for region in regions)
    c0 = max(1, first - CONTEXT_LINES)
    c1 = min(len(lines), last + CONTEXT_LINES)
    return ok, lines[c0 - 1:c1], c0, c1


def check_manifest(topic_dir) -> bool:
    topic = Path(topic_dir)
    manifest_path = topic / "evidence.json"
    try:
        raw = manifest_path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"error: cannot read evidence manifest {manifest_path}: {exc}", file=sys.stderr)
        return False
    try:
        data = json.loads(raw)
    except ValueError as exc:
        print(f"error: invalid JSON in {manifest_path}: {exc}", file=sys.stderr)
        return False
    if not isinstance(data, dict):
        print("error: evidence manifest must be a JSON object", file=sys.stderr)
        return False
    claims = data.get("claims")
    if not isinstance(claims, list) or not claims:
        print("error: evidence manifest must contain a nonempty 'claims' list", file=sys.stderr)
        return False

    src_dir = topic / "sources"
    passed = 0
    ok = True
    for ci, claim in enumerate(claims):
        if not isinstance(claim, dict):
            print(f"error: claim[{ci}] is not an object", file=sys.stderr)
            ok = False
            continue
        claim_text = claim.get("claim")
        if not isinstance(claim_text, str) or not claim_text.strip():
            print(f"error: claim[{ci}] 'claim' must be a nonblank string", file=sys.stderr)
            ok = False
        quotes = claim.get("quotes")
        if not isinstance(quotes, list) or not quotes:
            print(f"error: claim[{ci}] 'quotes' must be a nonempty list", file=sys.stderr)
            ok = False
            continue
        for qi, quote in enumerate(quotes):
            if not isinstance(quote, dict):
                print(f"error: claim[{ci}] quote[{qi}] is not an object", file=sys.stderr)
                ok = False
                continue
            matched, _, _, _ = verify(src_dir, quote)
            if matched:
                passed += 1
            else:
                where = quote.get("file")
                line = quote.get("line")
                print(
                    f"error: claim[{ci}] quote[{qi}] ({where}:{line}) "
                    "does not match the source",
                    file=sys.stderr,
                )
                ok = False

    if not ok:
        return False
    print(f"verified {passed} quote(s) across {len(claims)} claim(s)")
    return True


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify evidence.json quotations against sources/ in a survey directory."
    )
    parser.add_argument("topic_dir", help="survey directory containing evidence.json and sources/")
    args = parser.parse_args(argv)
    return 0 if check_manifest(args.topic_dir) else 1


if __name__ == "__main__":
    sys.exit(main())
