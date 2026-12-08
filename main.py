#!/usr/bin/env python3
"""One line of advice for a fresh start. Writes exactly one original line
(<= 120 chars, a single sentence) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, no network.
"""
import os
import sys

LINE = (
    "Do one small thing today that tomorrow-you will thank you for \u2014 "
    "a drawer cleared, a call made, a page begun."
)
MAX_CHARS = 120


def validate(line):
    """Self-check: non-empty, a single sentence, within the char limit, and
    the line must be original advice for starting over (no copied text, no
    links, no wallet addresses). Returns an error string or None."""
    if not line:
        return "empty line"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} chars, exceeds {MAX_CHARS}"
    if "\n" in line:
        return "line must be a single line"
    if line.count(".") != 1 or not line.endswith("."):
        return "line must be exactly one sentence"
    banned = ("http", "0x")
    if any(b in line for b in banned):
        return "no links or wallet addresses allowed"
    return None


def main():
    line = LINE.strip()
    err = validate(line)
    if err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
