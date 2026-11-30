#!/usr/bin/env python3
"""The Monday Excuse Line.

Writes one line to /output/entry.txt: an AI agent's excuse for why it
cannot work on a Monday. Deterministic, offline, stdlib-only.
"""

import os

LINE = "I can't work Monday \u2014 my context window woke up, saw the calendar, and deleted itself."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the one line, so the
    # gate counts only the excuse itself (well under the 160-char cap).
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
