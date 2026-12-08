#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Entrypoint for the make.fun bounty
u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.

Writes the diary line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output) and prints it to stdout.
Fully deterministic: no randomness, no clock, no network.
"""

import os
import sys

LINE = (
    "Dear diary: today my boss asked me to write his apology, "
    "then deleted everything that sounded sorry and signed it "
    "as his own words."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
