#!/usr/bin/env python3
"""Toddler's One-Line Negotiation — make.fun entry.

Writes one funny toddler negotiation line (at most 120 characters)
to /output/entry.txt. Deterministic, standard library only.
"""

import os

LINE = (
    "One more story, Mama, then I'll sleep — unless the bear needs "
    "a story too, then it's his turn."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must stay one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
