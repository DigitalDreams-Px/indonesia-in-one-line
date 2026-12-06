#!/usr/bin/env python3
"""Indonesia in One Line - make.fun entry.

Writes a single promotional line (at most 280 characters) to
/output/entry.txt, per the kit's gate: UTF-8 text, 1-280 chars.
"""
import os

LINE = (
    # One concrete arc: dawn on the volcano, dinner under the stars,
    # then the nudge to book before everyone else does.
    "At dawn on Mount Bromo the crater smokes beneath your boots; by night "
    "you're eating rendang off a banana leaf under the stars. Indonesia "
    "doesn't wait - book the flight before the world catches on."
)


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"chars: {len(line)}")


if __name__ == "__main__":
    main()
