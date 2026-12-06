#!/usr/bin/env python3
"""Entry for make.fun bounty "Your Job in 2027: The Sharpest Line".

Writes the single sharpest line about a developer's job in 2027 to
/output/entry.txt, exactly, with no trailing newline.
"""

import os

LINE = "By 2027, I spend my days deleting code the model wrote yesterday that the model swears it never wrote."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Write bytes, not text, so no platform newline translation can sneak in.
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(LINE.encode("utf-8"))
    # Guard: refuse to exit silently if the file drifted from the line.
    with open(os.path.join(out_dir, "entry.txt"), "rb") as f:
        assert f.read() == LINE.encode("utf-8"), "entry.txt does not match the line"


if __name__ == "__main__":
    main()
