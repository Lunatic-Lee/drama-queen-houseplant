#!/usr/bin/env python3
"""Drama Queen Houseplant — one-line entry.

Writes the contest line (the plant's own voice, about the neglect)
to /output/entry.txt, then reads it back and verifies it byte-for-byte
(round-trip check: the file on disk must equal the entry line exactly).
"""

import os
import stat

# The entry line, verbatim (116 chars / 21 words). Do not edit.
LINE = "I have been dying on your windowsill for 47 days, and you still introduce me to guests as 'the low-maintenance one.'"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Validate: non-empty, single line, 1-140 chars, UTF-8 encodable.
    if not LINE:
        raise ValueError("entry line is empty")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry line must be 1-140 chars, got {len(LINE)}")
    data = LINE.encode("utf-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)

    # Round-trip check: read the file back and require byte-for-byte equality.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("read-back mismatch: /output/entry.txt differs from the entry line")

    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    print(f"Wrote {len(data)} bytes to {OUTPUT_PATH} (mode {oct(mode)})")
    print(f"Entry: {LINE}")


if __name__ == "__main__":
    main()
