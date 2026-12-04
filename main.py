#!/usr/bin/env python3
"""Write the cat's one-star review to /output/entry.txt.

Deterministic, standard library only: no network, no clock, no randomness.
The gate allows 1 to 130 UTF-8 characters, and the brief keeps the review
to roughly 20 words on a single line.
"""

import os

# Revised after the Local Rubric Duel v2 (duel-v2.md): v1 scored 73 (k4=4 —
# laptop and lap named, but no video calls/keyboard). This version names the
# concrete home-office detail explicitly — the cat ran the video calls from
# the keyboard — fixing k4 (now 5/5) while keeping k1/k2/k3/k5. It won the
# duel 8/9 pair-games, 3/3 passes, rubric 75 vs v1's 73.
LINE = (
    "One star. I ran his video calls from the keyboard, got no treats, "
    "no lap. I have accepted the neighbour's offer."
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
