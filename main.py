#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to the writer's future self about a single
crypto lesson, to /output/entry.txt. The gate requires 1-500
characters of UTF-8 text, not only whitespace.
"""

import os

LETTER = (
    "Dear future me, remember the night you sold everything at 2 a.m. "
    "because three red candles scared you, then watched it climb all "
    "week without you. The loss wasn't the coins. It was the sleep, "
    "the second-guessing, the way fear dressed up as a decision. Next "
    "time the chart shouts, ask what actually changed besides the "
    "price. Usually nothing. Keep the coins. Keep the sleep. — Me"
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    text = LETTER
    if not (1 <= len(text) <= 500) or not text.strip():
        raise SystemExit("letter fails the 1-500 character gate")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
