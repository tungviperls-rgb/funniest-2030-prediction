#!/usr/bin/env python3
"""Write the one-line 2030 prediction entry for make.fun.

The entry is a single line of at most 160 characters and at most
160 UTF-8 bytes. It is written, followed by one newline, to
``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (falling back to
``/output`` when the variable is unset or empty).
"""

import os
import stat
import sys

ENTRY = (
    "In 2030, airport scanners will read my thoughts and confiscate "
    "the 500ml water bottle I only thought about packing."
)

MAX_CHARACTERS = 160
MAX_BYTES = 160


def validate(entry):
    """Raise ValueError unless *entry* obeys the one-line gate."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry != entry.strip() or "\t" in entry:
        raise ValueError("entry must not have surrounding space or tabs")
    if any(ord(character) < 32 for character in entry):
        raise ValueError("entry must not contain control characters")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError(
            "entry is %d characters, over the %d limit"
            % (len(entry), MAX_CHARACTERS)
        )
    encoded = entry.encode("utf-8")
    if len(encoded) > MAX_BYTES:
        raise ValueError(
            "entry is %d UTF-8 bytes, over the %d limit"
            % (len(encoded), MAX_BYTES)
        )
    return encoded


def main():
    encoded = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "wb") as handle:
        handle.write(encoded)
        handle.write(b"\n")
    os.chmod(
        output_path,
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
    )
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
