#!/usr/bin/env python3
"""Write the polite post-deletion note to /output/entry.txt."""

import os

LINE = (
    "Please forgive me, I deleted production, entirely my fault; "
    "mint's on the empty server, rebuild's on me tonight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
