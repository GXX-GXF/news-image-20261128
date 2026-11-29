#!/usr/bin/env python3
"""Write the bundled 28 November 2026 news image to /output/entry.png.

Deterministic by design: the output is a byte-for-byte copy of entry.png,
so repeated runs always produce identical output.
"""
import os
import shutil

def main():
    os.makedirs("/output", exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    shutil.copyfile(src, "/output/entry.png")

if __name__ == "__main__":
    main()
