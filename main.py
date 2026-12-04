#!/usr/bin/env python3
"""Write the cat's one-star review to /output/entry.txt.

Deterministic, standard library only: no network, no clock, no randomness.
The gate allows 1 to 130 UTF-8 characters, and the brief keeps the review
to roughly 20 words on a single line.
"""

import os

# Revised after the Local Rubric Duel (duel.md): the first draft only implied
# the grievance by comparison. This version states it directly — cold laptop,
# booked lap — so criterion 1 (a clear feline grievance about the owner's own
# setup) is met on the first read, and the neighbour offer stays the punchline.
LINE = (
    "One star. His laptop is cold, his lap is booked, and the neighbour "
    "feeds me at five sharp. I have accepted her offer."
)


def main() -> None:
    if not 1 <= len(LINE) <= 130 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} characters, outside the 1-130 gate")
    if len(LINE.split()) > 25 or "\n" in LINE:
        raise SystemExit("line breaks the brief: more than 25 words or not one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
