#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun entry.

Writes a single one-line excuse for skipping the gym today to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

The line: my smartwatch praised yesterday's 12,000 steps, then I realised
those steps were just me pacing the house hunting for the TV remote.
One vivid detail, a real-sounding excuse, and the payoff lands on the
last few words.
"""

import os

ENTRY = (
    "Skipping the gym today — my smartwatch congratulated me on "
    "yesterday's 12,000 steps, then I realised it counted me pacing "
    "while looking for the remote."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    # MAKEFUN_OUTPUT_DIR is a directory; /output/entry.txt is a full path.
    if out_dir.endswith("entry.txt"):
        path = out_dir
    else:
        path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = ENTRY
    if not (1 <= len(text) <= 200) or not text.strip():
        raise SystemExit("entry fails gate: must be 1-200 non-blank characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry fails gate: must be a single line")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
