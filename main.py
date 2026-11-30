#!/usr/bin/env python3
"""Write one robot-vacuum dating bio to the output directory.

The program holds a single hand-written bio line and drops it, with no
trailing newline, into entry.txt inside the output folder. It needs no
arguments, no network and no third-party packages.
"""

import os
from pathlib import Path

BIO = (
    "I mapped your whole apartment on our first date, so I know where the "
    "snacks, the socks, and you hide when you ghost me."
)


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(BIO, encoding="utf-8")


if __name__ == "__main__":
    main()
