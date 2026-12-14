#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You.

Writes one line (at most 25 words, 1-200 characters) in the voice of a
phone battery at 3% charge to /output/entry.txt. Deterministic: the
same bytes on every run. Stdlib only, no network, no input.
"""

import os

ENTRY = (
    "I'm at 3%: you gave Dan's phone 17% at the bar, then asked "
    "me to call your ride home. Ask Dan. He's at 41%."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of gate"
    assert len(ENTRY.split()) <= 25, "entry over 25 words"
    assert ENTRY.strip(), "entry is blank"
    assert "\n" not in ENTRY, "entry must be one line"
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
