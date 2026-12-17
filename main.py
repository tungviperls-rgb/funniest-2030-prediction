"""Funniest 2030 prediction in one line.

Writes the single-line entry to entry.txt inside the output directory
given by the MAKEFUN_OUTPUT_DIR environment variable (fallback /output).
"""

import os
import stat
import sys

ENTRY = (
    "In 2030, my landlord's drone inspects my balcony, counts 3 basil "
    "pots, and raises rent $40 for the 'garden view.'"
)

MAX_CHARS = 160
MAX_BYTES = 160


def validate(entry: str) -> tuple[int, int]:
    """Return (chars, bytes) after checking the one-line length gate."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not entry.startswith("In 2030,"):
        raise ValueError("entry must open as a 2030 prediction")
    chars = len(entry)
    size = len(entry.encode("utf-8"))
    if chars > MAX_CHARS:
        raise ValueError(f"entry is {chars} chars, limit is {MAX_CHARS}")
    if size > MAX_BYTES:
        raise ValueError(f"entry is {size} bytes, limit is {MAX_BYTES}")
    return chars, size


def main() -> int:
    chars, size = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)
    print(f"chars={chars} bytes={size}")
    print(f"wrote {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
