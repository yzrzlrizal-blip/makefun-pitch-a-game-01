#!/usr/bin/env python3
"""Pitch a Game in One Line.

Writes a single one-line game pitch (134 characters, one line, well
inside the 1-140 character gate) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and re-reads the file to verify the bytes round-trip.

The pitch: THE QUIET ENGINE — feed a city's loudest moments into a
machine, then steer its silence through streets where sound has become
solid. It names the game, shows its hook (sound made solid, silence
steered like a vehicle), and conjures one concrete moment of play in a
single line: collect noise, run the machine, drive what comes out.

Pure standard library, deterministic: the same line every run, no
network, no clock, no environment input beyond the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "THE QUIET ENGINE: Feed the city's loudest moments into a machine, "
    "then steer its silence through streets where sound has become solid."
)

MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(f"pitch is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        raise SystemExit("pitch must be a single line with no surrounding space")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    back = target.read_text(encoding="utf-8").rstrip("\n")
    if back != ENTRY:
        raise SystemExit("entry.txt round-trip mismatch")
    print(ENTRY)


if __name__ == "__main__":
    main()
