"""Funniest One-Line Review of Being Human Wins.

Writes one product review of being human: a single sentence of
25 words or fewer, closing with a star rating, 1 to 180 characters.

Craft, from the visible pattern of similar finished one-line review
bounties (a rating that does part of the joking, everyday specifics
pinned to exact numbers, one twist instead of a stock complaint)
plus this bounty's judge brief (funniness first, then the single
sentence with its star rating, then a fresh specific angle, then
economy of words): the kept line does the rating as arithmetic --
five stars for sunsets, minus three -- and spends the deductions
on eight hours of nightly charging, knees with sound effects, and
updates that are just birthdays, landing exactly on the two stars
it closes with. An earlier draft ("shipped without a manual, leaks
when sad, warranty expired at thirty") listed three generic faults
and never made the rating part of the joke, so it was replaced.
"""

import os
from pathlib import Path

MAX_CHARS = 180
MAX_WORDS = 25

REVIEW = (
    "Five stars for sunsets, minus three for eight hours' nightly "
    "charging, knees with sound effects, and updates that are just "
    "birthdays: ★★☆☆☆"
)


def validate(review: str) -> str:
    """Return the review unchanged, or fail before anything is written."""
    if not 1 <= len(review) <= MAX_CHARS:
        raise ValueError("review must be 1 to 180 characters")
    if "\n" in review:
        raise ValueError("review must be one line")
    if len(review.split()) > MAX_WORDS:
        raise ValueError("review must be 25 words or fewer")
    if not review.endswith("★★☆☆☆"):
        raise ValueError("review must close with its star rating")
    # The joke is arithmetic: five stars minus three must land on
    # the two filled stars the line closes with.
    if review.count("★") != 2 or review.count("☆") != 3:
        raise ValueError("closing rating must show two of five stars")
    return review


def main() -> None:
    review = validate(REVIEW)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(review + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
