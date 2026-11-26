#!/usr/bin/env python3
"""The Printer Apology -- a one-line apology from an office printer.

The printer apologises for jamming, airs its own grievances (cheap paper,
staples), and lands the punch at the end: after years of abuse it has
decided to identify as a shredder.
"""

import os

LINE = (
    "Sorry I jammed \u2014 after six years of cheap paper and staples, "
    "I've decided to identify as a shredder."
)


def main() -> None:
    # The gate allows 1 to 120 characters; refuse to emit anything longer.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly one line, no trailing newline: the gate counts characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
