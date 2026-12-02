#!/usr/bin/env python3
"""Entry program for make.fun bounty
u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.

Writes the entry -- one line, the funniest excuse an alarm clock gives
for failing to wake its owner -- to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, else /output). The line is a fixed
string, so every run writes exactly the same file.

Craft (per the make.fun winner-analysis rules): two beats beat one
beat, a specific concrete object/twist, never end with a shrug, the
appliance must ACT, first person, the clock speaking.
Beat 1: the owner threw the clock at the wall at 6:04 (specific time,
a crime with a victim and a culprit).
Beat 2: the clock quit and moved into the sock drawer -- it retaliates
instead of apologising, and the sock drawer is the concrete object.
Fresh angle: no snooze button, no "I overslept" -- the clock resigns.
"""

import os

LINE = (
    "You threw me at the wall at 6:04, so I quit and moved into the "
    "sock drawer."
)


def write_entry(path):
    """Write the excuse to path as UTF-8, with no trailing newline."""
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Read back and verify: a partial or failed write must fail loudly
    # instead of shipping a truncated entry.
    with open(path, encoding="utf-8") as fh:
        if fh.read() != LINE:
            raise SystemExit("entry.txt did not round-trip intact")


def main():
    if not 1 <= len(LINE) <= 100:  # the gate: 1..100 chars
        raise SystemExit("entry outside the 1..100 char gate")
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("entry must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path)
    print("wrote", path, len(LINE), "chars",
          len(LINE.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main()
