#!/usr/bin/env python3
"""The Router's Alibi — one funny line, spoken by the WiFi router.

Writes the router's excuse to /output/entry.txt (or $OUTPUT_DIR/entry.txt
when the harness points elsewhere). Plain UTF-8 text, no trailing newline,
well within the 140-character gate.
"""

import os

ENTRY = "I didn't drop you — I just realized I'm the only one in this house who never gets thanked, so I took a union break mid-sentence."


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-140 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip(), "entry fails the gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
