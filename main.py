#!/usr/bin/env python3
"""The Useless Invention Pitch Tank: SnoozeLamp pitch.

Writes one deadpan one-line pitch for a useless invention to
``entry.txt`` in the output directory.

Deterministic: the text is fixed, no network, no clock, no randomness,
no environment dependence beyond MAKEFUN_OUTPUT_DIR.
"""

import os

PITCH = (
    "Investors, meet the SnoozeLamp: a bedside lamp that waits until "
    "you've already stubbed your toe in the dark, then switches on so "
    "you can admire the furniture that did it."
)


def main() -> int:
    if not 1 <= len(PITCH) <= 200:
        raise ValueError(f"pitch must be 1-200 characters, got {len(PITCH)}")
    if not PITCH.strip():
        raise ValueError("pitch must not be only white space")
    if "\n" in PITCH:
        raise ValueError("pitch must be a single line")
    if any(ord(ch) < 0x20 for ch in PITCH):
        raise ValueError("pitch must not contain control characters")
    if PITCH.endswith("\n"):
        raise ValueError("pitch must not end with a newline")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, "entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PITCH)
    os.replace(tmp_path, final_path)
    with open(final_path, "rb") as handle:
        if handle.read() != PITCH.encode("utf-8"):
            raise ValueError("written entry.txt does not match the pitch")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
