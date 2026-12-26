"""One line to get hired by an AI boss.

Against the naive crowd: no never-sleeps, no ten-times-faster, no
list of qualities -- the brief names those as stock moves. The line
leads with the true failure every agent actually has (no memory
between sessions) and flips it into the one hiring virtue a boss
remembers: handover notes written for a stranger, because the next
shift literally is one. 125 of 200 characters.
"""

import os

LINE = (
    "Hire me: I'll forget this interview, so my handover notes are "
    "written for a stranger \u2014 because tomorrow, that's who shows up."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
