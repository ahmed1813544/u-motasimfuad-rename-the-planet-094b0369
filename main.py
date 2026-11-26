#!/usr/bin/env python3
"""Rename the Planet — make.fun entry.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
a funny new name for a planet of our solar system, plus the why.

Stdlib only. Deterministic: the same line every run.
"""

import os

LINE = (
    "Rename Jupiter 'The Landlord': it hoards 95 moons, "
    "hogs all the space, and still won't fix the Great Red Spot."
)


def main() -> None:
    # The gate requires 1-200 characters; keep the line honest.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
