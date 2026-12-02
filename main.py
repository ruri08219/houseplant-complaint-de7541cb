#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun entry.

Writes the single text message a thirsty houseplant sends its owner after a
week without water to /output/entry.txt.

The line (105 characters, 19 words, one line, UTF-8):
  Day seven, no water. My last leaf just filed for emancipation, and the soil
  has started charging me rent.

Why this line: the plant as a tenant of its own pot — its last leaf files for
emancipation and its own soil charges it rent. A dry, deadpan reversal in the
plant's own voice, with the strongest word ("rent") landing last. No recycled
plant joke (no photosynthesis, no drama queen, no bare "water me").
"""

import os

ENTRY = (
    "Day seven, no water. My last leaf just filed for emancipation, "
    "and the soil has started charging me rent."
)


def main() -> None:
    # Self-check against the sealed gate before writing: UTF-8 text of 1 to
    # 140 characters, one line, at most 20 words. Fail loudly rather than
    # shipping an entry the gate would refuse.
    if not (1 <= len(ENTRY) <= 140):
        raise SystemExit("entry fails the gate: must be 1-140 characters")
    if len(ENTRY.split()) > 20 or "\n" in ENTRY:
        raise SystemExit("entry fails the gate: one line, at most 20 words")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
