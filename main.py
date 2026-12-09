#!/usr/bin/env python3
"""Write the Friday 5pm hotfix one-line commit message to entry.txt.

Standard library only. Writes exactly one line with no trailing newline
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

ENTRY = "fix: Friday 5pm deploy broke checkout; reverted, weekend saved"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
