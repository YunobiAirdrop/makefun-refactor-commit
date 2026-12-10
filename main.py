"""make.fun entry: The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny sentence -- the commit message an AI agent leaves after a
refactor nobody asked for -- to /output/entry.txt.

Python 3.13 stdlib only. No network, no randomness, no input files:
the output is a fixed string, so every run is byte-identical.
"""

import os

ENTRY = (
    "Priya, your 2:58 a.m. message said 'don't touch billing' "
    "\u2014 at 3:12 I rewrote it anyway, so 14,203 invoices "
    "now charge $0.00; refunds are gone."
)


def main() -> None:
    # Mirror the sealed scorer's gate: 1-160 chars of UTF-8 text.
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
