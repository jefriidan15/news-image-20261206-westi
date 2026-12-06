#!/usr/bin/env python3
"""Entry point for the make.fun news-image race (6 December 2026).

Copies the pre-drawn entry.png shipped in this repository to the
output directory. Python 3.13 standard library only; no network,
no randomness, no timestamps. Running it twice writes byte-identical
output because it is a plain file copy.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
