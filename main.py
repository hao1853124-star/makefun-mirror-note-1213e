#!/usr/bin/env python3
"""Sticky-note inspection for the bathroom mirror line.

The note has three jobs before coffee: blame the mirror, reassure
the reader, and say where the keys are.  This script reads
entry.txt, verifies all three beats in that order, and sticks the
note into /output/entry.txt.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTE = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
CAP = 140
BEATS = ("mirror is lying before coffee", "You're fine, you're loved",
         "keys are in the fruit bowl again")


def peel_note() -> str:
    raw = NOTE.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise SystemExit("a BOM will not stick to glass")
    if raw.endswith((b"\n", b"\r")):
        raise SystemExit("one line, no trailing newline curling off")
    return raw.decode("utf-8")


def inspect(line: str) -> list[str]:
    smudges = []
    if "\n" in line:
        smudges.append("one line; the mirror is not a diary")
    if len(line) > CAP:
        smudges.append(f"{len(line)} chars, cap is {CAP}")
    seen = []
    for beat in BEATS:
        if beat not in line:
            smudges.append(f"missing beat: {beat!r}")
        else:
            seen.append(line.index(beat))
    if seen != sorted(seen):
        smudges.append("blame, reassure, then keys — in that order")
    if line.count(".") != 2:
        smudges.append("two sentences: verdict, then comfort plus keys")
    if "  " in line or line != line.strip():
        smudges.append("double spaces fog the glass")
    if "again." not in line:
        smudges.append("end on 'again' — this is not the first morning")
    if not 14 <= len(line.split()) <= 24:
        smudges.append("readable in one bleary glance")
    return smudges


def main() -> int:
    line = peel_note()
    smudges = inspect(line)
    if smudges:
        for smudge in smudges:
            print(f"wipe and rewrite: {smudge}", file=sys.stderr)
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(line, encoding="utf-8")
    print(f"note stuck: {len(line)}/{CAP} chars, "
          f"{line.count(' ') + 1} words, keys located")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
