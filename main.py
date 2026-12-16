#!/usr/bin/env python3
"""Write the cat's 3 A.M. text to entry.txt.

Dependency-free and deterministic: no network, no randomness, no input.
The output directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os

ENTRY = (
    "3 a.m. inspection done: house is safe, plant is guilty, "
    "now come witness me ignoring the breakfast i just demanded."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    assert "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
