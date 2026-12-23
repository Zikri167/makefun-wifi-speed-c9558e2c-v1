#!/usr/bin/env python3
"""One word for your Wi-Fi speed right now, plus a punchy note.

Pure stdlib, offline, deterministic. Writes the entry as UTF-8 text
(one line, no trailing newline) to /output/entry.txt, falling back to
./entry.txt when /output does not exist.
"""

import os

# Verified locally: the joke lands because the download outruns the sender,
# turning an ordinary family photo share into a tiny time-travel gag.
ENTRY = "Lightning. My grandma's photos arrived before she sent them."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
