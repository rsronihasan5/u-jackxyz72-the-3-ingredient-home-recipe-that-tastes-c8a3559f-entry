#!/usr/bin/env python3
"""Write the 3-ingredient recipe line to /output/entry.txt.

From-scratch entry for the make.fun bounty
"The 3-Ingredient Home Recipe That Tastes Expensive".
Python standard library only.
"""

import os
import shutil

LINE = (
    "Crush 500g boiled baby potatoes flat, roast in 50g butter "
    "25 minutes at 220°C, add 30g Parmesan for final 5: "
    "shattering edges, lacy crust, steakhouse-rich."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def clean_output_dir(path):
    """Remove only the contents of path, never the directory itself."""
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clean_output_dir(OUTPUT_DIR)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
