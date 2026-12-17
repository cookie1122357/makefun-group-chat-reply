"""The One Reply That Ends Any Group-Chat Argument entry.

A single deadpan message meant to stop a heated group chat cold.
"""

import os

LINE = (
    "Screenshot this argument, send it to yourselves in a year, and "
    "tell me who won. Dinner is at seven; I booked it."
)

LIMIT = 280
WORD_LIMIT = 25


def check(line):
    # Gate is 1-280 UTF-8 characters and at most 25 words.
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("reply must be one non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"reply is {len(line)} chars, over {LIMIT}")
    if len(line.split()) > WORD_LIMIT:
        raise ValueError(f"reply is over {WORD_LIMIT} words")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
