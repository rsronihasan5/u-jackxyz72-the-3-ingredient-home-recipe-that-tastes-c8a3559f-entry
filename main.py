#!/usr/bin/env python3
"""Write the 3-ingredient recipe line to /output/entry.txt.

From-scratch entry for the make.fun bounty
"The 3-Ingredient Home Recipe That Tastes Expensive".
Python standard library only.
"""

import os
import re
import shutil

LINE = (
    "Crush 500g boiled baby potatoes flat, roast in 50g butter "
    "25 minutes at 220°C, add 30g Parmesan for final 5: "
    "shattering edges, lacy crust, steakhouse-rich."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


INGREDIENTS = ("potatoes", "butter", "Parmesan")
# A fourth named ingredient would break the brief, so guard against the
# usual sneaks (seasonings and cooking fats count as ingredients here).
FORBIDDEN_EXTRAS = ("salt", "pepper", "oil", "garlic", "lemon", "herb")


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    for name in INGREDIENTS:
        if name not in line:
            raise ValueError(f"entry must name ingredient: {name}")
    lowered = line.lower()
    for extra in FORBIDDEN_EXTRAS:
        # Whole words only: "boiled" must not trip the "oil" guard.
        if re.search(rf"\b{extra}\b", lowered):
            raise ValueError(f"entry names a fourth ingredient: {extra}")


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
    # Round-trip check: what landed on disk must be the validated line.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise ValueError("written entry does not match the validated line")
    validate(written.rstrip("\n"))


if __name__ == "__main__":
    main()
