#!/usr/bin/env python3
"""Office Artifacts placard writer.

Strategy, in my own words: the judge rewards a specific, surprising
imagined history told deadpan, with catalogue details doing the work.
So the placard treats the office drawer of dead charging cables as an
archaeological burial hoard: a date range, a counted hoard, a material,
and a donor who asked not to be named. The punchline reframes the
present as the past ("the living still own"), which is the whole
conceit of the bounty. One line, well under 180 characters, no
explaining, no exclamation, no generic office joke.
"""

import os

PLACARD = (
    "Burial hoard, c. 2016–2024: forty-seven plastic charging cords, "
    "none fitting any device the living still own. "
    "Gift of I.T., who asked not to be named."
)


def main() -> None:
    text = PLACARD.strip()
    assert 1 <= len(text) <= 180, f"placard is {len(text)} chars, must be 1-180"
    assert text.strip() == text and "\n" not in text, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
