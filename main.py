#!/usr/bin/env python3
"""A 2030 prediction in which the rent stays put and the front door starts charging.

Running this file writes that single line, exactly as entered, into
entry.txt inside the output folder the sandbox provides.
"""

import os

# Final line: 173 characters (limit 180), one line, no trailing newline.
PREDICTION = "In 2030 my landlord won't raise the rent; he'll just make the smart lock charge $4 every time I come home after midnight and call it 'premium access to your own front door.'"


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(PREDICTION)
    print(path, len(PREDICTION), "characters")


if __name__ == "__main__":
    main()
