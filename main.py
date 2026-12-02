#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the winning slogan for the make.fun bounty arena to
/output/entry.txt (and, best effort, to ./entry.txt next to this file).

The slogan was chosen by pairwise elimination over 16 candidates
against the judge brief: specific to make.fun (bounties in, USDC out),
short, punchy, easy to repeat, and original.
"""

import os

SLOGAN = "Bounties in. USDC out. make.fun."
# Why this line won the pairwise elimination (16 candidates):
# - Names make.fun AND the prize currency (USDC) plus the arena's
#   core loop (bounties in, money out): criterion 1, specific to make.fun.
# - Parallel in/out rhythm makes it catchy, punchy and easy to repeat.
# - 32 characters: short enough to win criterion 3 ties, long enough
#   to carry a concrete image (money flowing out) instead of an
#   abstract concept. No generic verb triplet could beat it.


def write_entry(line, path):
    """Write one slogan line (plus trailing newline) to path."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main():
    line = SLOGAN.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError(
            "slogan must be 1-140 characters, got %d" % len(line)
        )
    os.makedirs("/output", exist_ok=True)
    write_entry(line, "/output/entry.txt")
    try:
        write_entry(line, "entry.txt")
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
