#!/usr/bin/env python3
"""Write the one-line 2030 prediction entry to entry.txt.

The competition asks for a single funny prediction about 2030, in at
most 160 characters. This script keeps that line in one constant,
checks it against the rules before touching the filesystem, and then
publishes it atomically so a reader never sees a half-written file.
"""

import os
import sys
from pathlib import Path

# The entry itself: one line, 116 characters. A unionized robot vacuum
# with Sundays off and a picket sign over exactly 3 crumbs.
ENTRY = (
    "In 2030, my robot vacuum will unionize, demand Sundays off, "
    "and leave a tiny picket sign by the 3 crumbs it refused."
)

MAX_CHARS = 160
MAX_BYTES = 160


def validate(text):
    """Raise ValueError unless text obeys every entry rule."""
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no newlines")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    for ch in text:
        code = ord(ch)
        if ch == "\t" or code < 32 or code == 127:
            raise ValueError(f"entry contains a control character: U+{code:04X}")
    if len(text) > MAX_CHARS:
        over = len(text) - MAX_CHARS
        raise ValueError(
            f"entry is {len(text)} chars, {over} over the {MAX_CHARS}-char limit"
        )
    size = len(text.encode("utf-8"))
    if size > MAX_BYTES:
        raise ValueError(f"entry is {size} UTF-8 bytes, limit is {MAX_BYTES}")


def main():
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Write to a sibling temp file first, then rename over the target:
    # os.replace is atomic on the same filesystem.
    tmp = target.with_name(target.name + ".tmp")
    tmp.write_text(ENTRY, encoding="utf-8")
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
