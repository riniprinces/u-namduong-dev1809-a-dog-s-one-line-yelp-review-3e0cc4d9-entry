#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review -- make.fun entry.

The program writes a single dog-written Yelp review to
/output/entry.txt. The review is fixed text: running the
program twice produces byte-identical output, because there
is no randomness, no clock reading and no network access.
Only the Python standard library is used.

The review: a dog rates a piece of dropped cheese. The dog's
priorities -- food hitting the floor, the sacred three-second
window, inhaling it whole -- drive the five-star verdict, and
the last line lands the joke.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The review is assembled from its beats so each beat can be
# read on its own line. Joined with single spaces, it is one
# line of plain text, well inside the 1-200 character gate.
REVIEW_PARTS = [
    "★★★★★",
    "A piece of cheese hit the floor and everyone froze",
    "for three whole seconds.",
    "I have never felt so alive.",
    "Ate it in one bite.",
    "No notes.",
    "Would inhale again.",
]


def build_review() -> str:
    """Join the review beats into the single review line."""
    return " ".join(REVIEW_PARTS)


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the review text to the output path as UTF-8."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    review = build_review()
    if not 1 <= len(review) <= 200:
        raise ValueError(
            "review must be 1-200 characters, got %d" % len(review)
        )
    write_entry(review)


if __name__ == "__main__":
    main()
