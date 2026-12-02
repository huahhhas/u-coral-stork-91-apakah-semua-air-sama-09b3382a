#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer for make.fun program/v1.

Writes a single original Indonesian one-liner (1-140 chars) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt for local runs).
Deterministic: the same line on every run, no input, no network.
"""

import os

LINE = (
    "Tidak \u2014 semua air itu H2O, tapi air mineral berani mahal "
    "karena botolnya lebih pede daripada air keran."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
