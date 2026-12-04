#!/usr/bin/env python3
"""Sum Dec 4 entry: copy the bundled front page to the output directory.

The image (entry.png) is the entry: a one-page newspaper summary of Friday
4 December 2026 world news, rendered in code. This program only copies it,
byte for byte, so both runs write identical bytes. Standard library only.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    shutil.copyfile(SRC, OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
