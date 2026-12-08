#!/usr/bin/env python3
"""Write the office one-liner entry to entry.txt.

Deterministic: no network, no clock, no randomness. The joke is a single
line, validated before anything is written, then written to the directory
named by MAKEFUN_OUTPUT_DIR (falling back to a local "output" directory).
"""

import os
import sys

JOKE = (
    "Our office plant has survived three layoffs and two managers, "
    "and nobody admits to watering it \u2014 it just got named "
    "employee of the month."
)


def main():
    # Self-checks, one at a time so a failure names its own reason.
    if not JOKE or not JOKE.strip():
        print("entry failed self-check: empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in JOKE or "\r" in JOKE:
        print("entry failed self-check: not a single line", file=sys.stderr)
        return 1
    if not 1 <= len(JOKE) <= 280:
        print("entry failed self-check: length outside 1-280", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
