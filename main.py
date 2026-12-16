#!/usr/bin/env python3
"""Write the one-line 2030 prediction entry to entry.txt."""

import os
import sys
from pathlib import Path

# Present tense ("sides"/"locks") lands the betrayal as already happening,
# which is funnier and shorter than the future-tense draft.
ENTRY = (
    "In 2030, my thermostat sides with Mai at 68 degrees and "
    "locks me out of the app -- marriage has a third vote."
)


def validate(entry: str) -> None:
    """Enforce the bounty gate: one plain line, no links, <=155 chars/bytes."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if "http://" in entry or "https://" in entry or "www." in entry:
        raise ValueError("entry must not contain links")
    if len(entry) > 155:
        raise ValueError(f"entry is {len(entry)} chars, over the 155 limit")
    if len(entry.encode("utf-8")) > 155:
        raise ValueError(
            f"entry is {len(entry.encode('utf-8'))} bytes, over the 155 limit"
        )


def write_entry() -> Path:
    """Write ENTRY to the first usable output directory.

    Preference order: $MAKEFUN_OUTPUT_DIR, then /output, and only if
    neither works, beside this script (which may be read-only).
    """
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.append(Path("/output"))

    errors = []
    for directory in candidates:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(ENTRY + "\n", encoding="utf-8")
            return target
        except OSError as exc:
            errors.append(f"{directory}: {exc}")

    # Last resort only: beside the script. Wrapped so a read-only
    # script directory cannot crash a run that already succeeded
    # above (that path returns before reaching here).
    try:
        target = Path(__file__).resolve().parent / "entry.txt"
        target.write_text(ENTRY + "\n", encoding="utf-8")
        return target
    except OSError as exc:
        errors.append(f"script dir: {exc}")

    raise OSError("could not write entry.txt anywhere: " + "; ".join(errors))


def main() -> int:
    validate(ENTRY)
    target = write_entry()
    print(ENTRY)
    print(f"chars={len(ENTRY)} bytes={len(ENTRY.encode('utf-8'))}")
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
