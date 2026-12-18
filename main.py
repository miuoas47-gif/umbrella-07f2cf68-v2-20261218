#!/usr/bin/env python3
"""Write one line: an umbrella's excuse for vanishing in the rain.

The joke is built as a tiny betrayal story rather than a generic
complaint about getting wet: a public humiliation (flipped inside
out, ribs showing), the owner's disloyal reaction (filming it), and
a disproportionate escape plan (witness protection in a taxi) as
the closing twist.
"""
import os
from pathlib import Path

LINE = (
    "Sorry I vanished — the wind flipped me inside out at the bus stop, "
    "all eight ribs showing, and you filmed it, so I'm in witness "
    "protection in the back of a taxi."
)


def main() -> None:
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    path = Path(out_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
