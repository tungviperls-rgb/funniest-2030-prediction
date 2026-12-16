#!/usr/bin/env python3
"""Funniest 2030 Prediction in One Line — entry writer.

Writes a single wholesome, realistic one-line prediction about 2030
to entry.txt inside $MAKEFUN_OUTPUT_DIR (falling back to /output),
validating it against the competition gate before writing.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "In 2030, my toothbrush reports to Dr. Lee: flossed twice all year, "
    "brushed 40 seconds -- betrayed by my own bathroom."
)

MAX_CHARS = 160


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
    lowered = text.lower()
    for marker in ("http://", "https://", "www."):
        if marker in lowered:
            raise ValueError("entry must not contain links")
    text.encode("utf-8")  # gate requires valid UTF-8 text


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)} / {MAX_CHARS}")
    print(f"bytes: {len(ENTRY.encode('utf-8'))}")
    print(f"wrote: {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
