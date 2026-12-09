#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — writes one commit message to /output/entry.txt."""
import os
import sys

LINE = "refactor: renamed one variable. 213 files came along for the ride."


def _check(text: str) -> str:
    # Gate from the kit: 1-140 characters, single line, no surrounding whitespace.
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, gate is 1-140"
    assert text == text.strip() and "\n" not in text
    return text


def main() -> int:
    text = _check(LINE.strip())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
