#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line entry.

Writes one deadpan resignation letter from an alarm clock to
/output/entry.txt. The line won a blind 14-candidate tournament
(batch 2): long service counted in mornings, two betrayals (the owner
thanked the snooze button and blamed the clock for the traffic), and a
deadpan handover to the sunrise, which takes no requests.
Deterministic: the same line, byte for byte, on every run.
"""

import os

LINE = "After 1,825 mornings at 6:30 sharp, I resign. You thanked the snooze button and blamed me for the traffic. The sunrise starts Monday. It does not take requests."


def main() -> None:
    # The gate allows 1-199 characters; refuse to write an out-of-range
    # line rather than submit an entry the scorer would mark invalid.
    assert 1 <= len(LINE) <= 199, "entry line must be 1-199 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Pin the file readable for whoever grades it next; this machine's
    # default permissions would otherwise keep it private to us.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
