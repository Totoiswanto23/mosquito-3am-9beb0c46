#!/usr/bin/env python3
"""Entry for make.fun bounty: The Mosquito That Found You at 3 A.M.: One Line.

Writes one funny line (at most 100 characters), spoken by the mosquito,
naming the time, the place in the room, and where on the body it bit.
"""

import os
from pathlib import Path

ENTRY = (
    "3 a.m., behind the laundry basket: I bit your left elbow, "
    "the only part not in witness protection."
)


def validate(text: str) -> str:
    """Return text if it is a legal one-line entry, else raise ValueError."""
    if not 1 <= len(text) <= 100:
        raise ValueError(f"entry must be 1-100 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain a double space")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError(f"entry contains a control character: {ch!r}")
    # The brief requires all three: the time, a place in the room, a bite spot.
    for required in ("3 a.m.", "laundry basket", "left elbow"):
        if required not in text:
            raise ValueError(f"entry must name {required!r}")
    return text


def main() -> None:
    line = validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"{line} ({len(line)} characters)")


if __name__ == "__main__":
    main()
