#!/usr/bin/env python3
"""Late Line, Big Laugh — a make.fun bounty entry.

Writes one short line, the funniest excuse for being late to work,
to /output/entry.txt. Stdlib only; no arguments; no network.

The write is atomic: the text goes to a temporary file in the same
directory, then os.replace moves it into place, then chmod sets 644.
"""

import os

ENTRY = (
    "My satnav sent me down a farm track, a cow stared at my car for "
    "ten minutes, and I lost the staring contest, so I had to reverse out."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise SystemExit("entry must be 1 to 140 non-blank characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
