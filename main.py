#!/usr/bin/env python3
"""Copy the diagonal-edition image (3 Dec 2026) to the output directory."""
import os
import shutil

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.png"), os.path.join(out, "entry.png"))

if __name__ == "__main__":
    main()
