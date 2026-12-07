#!/usr/bin/env python3
"""Write the one-line joke to the competition output directory.

entry.txt beside this file is the single source of truth for the joke; it is
read, stripped of its trailing newline and written back out verbatim, so every
run produces identical bytes.
"""

import os
import pathlib

SOURCE = pathlib.Path(__file__).resolve().parent / "entry.txt"


def joke() -> str:
    """The one-line entry: UTF-8, one line, no trailing whitespace."""
    return SOURCE.read_text(encoding="utf-8").strip()


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(joke(), encoding="utf-8")


if __name__ == "__main__":
    main()
