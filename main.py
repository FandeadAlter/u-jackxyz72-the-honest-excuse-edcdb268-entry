#!/usr/bin/env python3
"""The Honest Excuse: print one line, the excuse for a missed deadline.

The grader reads the line from /output/entry.txt (1-280 characters);
printing it too keeps `python3 main.py` showing exactly the entry.
"""

import os

LINE = (
    "Sorry, I drafted this apology on Wednesday, sat through Thursday's "
    "meetings about the report, renamed the file three times on Friday, "
    "and somehow did everything except the report."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass  # Local run without a writable /output: stdout still carries it.
    print(LINE)


if __name__ == "__main__":
    main()
