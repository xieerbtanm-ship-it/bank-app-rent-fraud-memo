#!/usr/bin/env python3
"""Entry for a make.fun self-incriminating bug-lines bounty.

Writes exactly one funny line to /output/entry.txt (UTF-8).
An optional alternate output path may be given as argv[1] for
local testing; the parent directory is created if needed.
"""

import sys
from pathlib import Path

LINE = (
    "Bank app flagged my rent payment as fraud because I wrote "
    "'definitely not rent, just a normal transfer' in the memo"
)

DEFAULT_OUTPUT = Path("/output/entry.txt")


def write_entry(output_path: Path) -> Path:
    """Write the entry line to *output_path* and return the path."""
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line length {len(LINE)} outside 1-200 chars")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    return output_path


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    output_path = Path(args[0]) if args else DEFAULT_OUTPUT
    write_entry(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
