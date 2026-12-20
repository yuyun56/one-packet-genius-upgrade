#!/usr/bin/env python3
"""One Packet, One Genius Upgrade - one-sentence entry."""

import os
from pathlib import Path

ENTRY = (
    "Whisk the seasoning into hot mayo with a splash of noodle water, "
    "toss the drained noodles through it, and top with a jammy egg for "
    "glossy, creamy, umami-rich strands."
)


def main() -> None:
    # Competition guard: one sentence on one line, at most 180 characters.
    assert "\n" not in ENTRY and len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
