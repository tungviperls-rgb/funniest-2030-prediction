#!/usr/bin/env python3
"""Funniest 2030 Prediction in One Line - entry writer (v3).

Writes a single wholesome, realistic one-line prediction about 2030
to entry.txt inside $MAKEFUN_OUTPUT_DIR (falling back to /output),
validating it against the competition gate before writing.
"""

import os
import stat
import sys
from pathlib import Path

ENTRY = (
    "In 2030, my cat Miso gets the doorbell alert 10 seconds before me, "
    "so I knock on my own door and wait for her permission."
)

MAX_CHARS = 160
MAX_BYTES = 160


def validate(text: str) -> None:
    """Raise ValueError if the entry breaks the competition gate."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over the {MAX_CHARS} gate")
    byte_count = len(text.encode("utf-8"))
    if byte_count > MAX_BYTES:
        raise ValueError(f"entry is {byte_count} bytes, over the {MAX_BYTES} gate")
    lowered = text.lower()
    for marker in ("http://", "https://", "www."):
        if marker in lowered:
            raise ValueError("entry must not contain links")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Write atomically via a temp file in the same directory, then verify
    # the round-trip so a partial write can never pass as the entry.
    tmp = output_dir / ".entry.txt.tmp"
    tmp.write_text(ENTRY + "\n", encoding="utf-8")
    tmp.chmod(0o644)
    os.replace(tmp, target)
    if target.read_text(encoding="utf-8") != ENTRY + "\n":
        raise RuntimeError("written entry does not match ENTRY")
    print(ENTRY)
    print(f"characters: {len(ENTRY)} / {MAX_CHARS}")
    print(f"bytes: {len(ENTRY.encode('utf-8'))} / {MAX_BYTES}")
    print(f"mode: {oct(stat.S_IMODE(target.stat().st_mode))}")
    print(f"wrote: {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
