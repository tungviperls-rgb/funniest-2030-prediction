#!/usr/bin/env python3
"""Write the one-line 2030 prediction entry for the make.fun bounty."""

import os
import stat
from pathlib import Path

ENTRY = (
    "In 2030, my dog's translator collar will reveal he doesn't "
    "call me Dad, just 'the tall snack intern.'"
)
MIN_CHARS = 1
MAX_CHARS = 160
MAX_BYTES = 160


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    # Reject tabs and other control characters: they can break the
    # one-line gate or render invisibly in the judged entry.
    for ch in entry:
        if ch == "\t" or ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError(
                f"entry contains forbidden control character U+{ord(ch):04X}"
            )
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    chars = len(entry)
    size = len(entry.encode("utf-8"))
    if not MIN_CHARS <= chars <= MAX_CHARS:
        raise ValueError(
            f"entry is {chars} characters; gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    if size > MAX_BYTES:
        raise ValueError(f"entry is {size} bytes; gate is {MAX_BYTES}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
