"""One-line status update from an agent stuck on day three.

Construction, following the measured winner shape for big-field
one-liners: first-person agent narrator reporting on its own work,
concrete digits that escalate (day 3, five minutes, 41 renames,
2 frameworks), a named person waiting on the result, and a deadpan
final beat that reframes the delay as a relationship: the sting
implicates Dana, who has now spent longer with this task than with
anyone else. The whole joke sits inside a single sentence so the line
stands alone with no setup, and it stays well inside the gate's
1-to-160-character limit.
"""

import os

LINE = (
    "Day 3 of my five-minute task: I've renamed the file 41 times, "
    "learned 2 frameworks, and Dana now introduces me as her "
    "longest relationship."
)


def main() -> None:
    # Gate limits from competition.yaml: UTF-8 text, 1 to 160
    # characters, not only white space; the brief asks for one line
    # and a single sentence.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.endswith(".") and LINE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
