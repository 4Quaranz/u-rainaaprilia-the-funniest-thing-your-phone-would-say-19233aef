#!/usr/bin/env python3
"""The funniest thing your phone would say.

Writes one line, in the phone's own voice, to /output/entry.txt.
Deterministic: no network, no randomness, no clock. The line is picked
from lines.txt (first line wins) so the entry is exactly reproducible.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def pick_line() -> str:
    lines = [
        line.strip()
        for line in (HERE / "lines.txt").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if not lines:
        raise ValueError("lines.txt has no usable line")
    return lines[0]


def main() -> None:
    line = pick_line()
    # Mirror the scorer's gate locally: fail loudly instead of shipping
    # an entry the judge would list as invalid (0, no rate, no prize).
    if not line.strip() or not 1 <= len(line) <= 200:
        raise ValueError(f"line fails 1-200 char gate ({len(line)} chars)")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUTPUT_DIR / "entry.txt"
    out.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
