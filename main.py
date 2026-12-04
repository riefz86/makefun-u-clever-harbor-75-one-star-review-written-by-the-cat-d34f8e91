#!/usr/bin/env python3
"""One-star review, written by the cat.

The entry is one funny one-star review from a house cat about its
owner's work-from-home setup. This script is only the delivery
mechanism: it holds the review as a constant, checks it against the
house gate (a single line of 1-130 characters), writes it to
/output/entry.txt, then reads it back to prove the file holds exactly
what was checked. Standard library only, no network, no randomness.
"""

import os
import sys

REVIEW = (
    "One star. The human's 'office' is my sunbeam, his keyboard is "
    "my bed, and he still expects rent in kibble."
)

LIMIT = 130
DESTINATION = "/output/entry.txt"

# Premises other entrants already used; the review must not reuse one.
TAKEN_PREMISES = (
    "smart fridge",
    "houseplant",
    "fitness tracker",
    "existential crisis",
    "mercury retrograde",
    "cold pizza",
)


def validate(review):
    """Enforce the house gate before anything is written to disk."""
    stripped = review.strip()
    if review != stripped:
        raise ValueError("review has leading or trailing whitespace")
    if not stripped:
        raise ValueError("review is empty")
    if len(review) > LIMIT:
        raise ValueError("review is %d chars, over the %d limit"
                         % (len(review), LIMIT))
    if "\n" in review or "\r" in review:
        raise ValueError("review must fit on one line")
    for char in review:
        if ord(char) < 32:
            raise ValueError("review contains a control character")
    words = len(stripped.split())
    if not 10 <= words <= 30:
        raise ValueError("review is %d words, expected about 20" % words)
    lowered = review.lower()
    for premise in TAKEN_PREMISES:
        if premise in lowered:
            raise ValueError("review reuses a taken premise: %s" % premise)


def deliver(review):
    """Write the checked review and verify it by reading it back."""
    validate(review)
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(review + "\n")
    with open(DESTINATION, "r", encoding="utf-8") as handle:
        stored = handle.read().rstrip("\n")
    validate(stored)
    if stored != review:
        raise ValueError("stored text differs from the checked review")
    words = len(stored.split())
    print("wrote %d chars (%d words) to %s" % (len(stored), words, DESTINATION))
    print(stored)


def main(argv=None):
    del argv
    deliver(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
