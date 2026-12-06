#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — entry program.

Writes a single line (a prediction/roast about what AI does to one specific
job by 2027) to /output/entry.txt. Deterministic: the same text every run.
Standard library only; no network; no input files; no timestamps.

Usage: python3 main.py
The grader runs this program twice in a sandbox; both runs must write the
identical file.
"""

import os
import stat

TEXT = (
    "By 2027, AI will transcribe every word of your trial \u2014 "
    "except the one the judge mumbles, which it bills as 'inaudible' at $400 an hour."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    data = TEXT.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # G1 (platform-makefun.txt): output files must be readable by everyone.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
