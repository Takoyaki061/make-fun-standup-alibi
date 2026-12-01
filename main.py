#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one sentence — the funniest excuse for missing the morning
standup — to /output/entry.txt. Stdlib only, no network, no secrets.
"""

import os

LINE = (
    'My calendar\'s autocorrect turned "standup" into "standoff," '
    "so I showed up at the wrong building fully prepared to negotiate."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 180
    # characters, not only white space. Fail loudly here rather than
    # ship an entry the scorer refuses.
    if not 1 <= len(LINE) <= 180 or not LINE.strip():
        raise SystemExit(f"entry line is {len(LINE)} chars, outside 1-180")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
