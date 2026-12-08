#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice (1-120 characters, one sentence) to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys

LINE = "Do one small thing today that tomorrow-you will thank you for \u2014 a drawer cleared, a call made, a page begun."

MAX_CHARS = 120


def validate(line):
    """Reject anything that is not one valid line of advice."""
    if not line or not line.strip():
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "http" in line or "0x" in line:
        raise ValueError("line must not contain links or hex-like substrings")
    return line.strip()


def main():
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    try:
        os.chmod(entry_path, 0o644)
    except OSError:
        pass

    return 0


if __name__ == "__main__":
    sys.exit(main())
