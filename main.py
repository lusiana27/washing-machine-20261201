"""The Funniest Thing Your Washing Machine Would Say.

Writes the entry line to /output/entry.txt using only the Python
standard library. No network calls, no third-party imports.
"""

import os

ENTRY_LINE = "I ate one sock and kept the other one as a warning to the rest of the load."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # Create /output if missing; never delete the /output folder itself.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
