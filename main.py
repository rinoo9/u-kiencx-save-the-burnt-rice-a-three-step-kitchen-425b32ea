#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes the three-step entry to entry.txt inside the output directory
named by MAKEFUN_OUTPUT_DIR (falling back to /output), and prints it.
"""

import os

ENTRY = (
    "1. Don't stir. Spoon only the pale top rice into a clean pot; "
    "leave the black crust behind. "
    "2. Lay a slice of white bread on top, lid on, steam 5 min to soak up smoke. "
    "3. Fluff, fold in butter and lemon zest, serve like you meant it."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(os.path.abspath(output_dir), "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
