#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to /output/entry.txt."""

import os

LINE = 'Bug: your calendar invited my boss to "Fake Sick Day — Do Not Tell Boss" on Friday, and he accepted'


def _write(path: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


def main() -> None:
    # Competition contract: exactly one line, 1-200 UTF-8 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        _write(os.path.join("/output", "entry.txt"))
    except OSError:
        # Local fallback for testing outside the grading sandbox.
        _write("entry.txt")


if __name__ == "__main__":
    main()
