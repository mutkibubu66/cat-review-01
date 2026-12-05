#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes exactly one short one-star review, in the voice of a house cat,
of its owner's work-from-home setup -- about 20 words -- to
/output/entry.txt. Deterministic: the same line every run.
Pure standard library only.
"""

import os
import sys

REVIEW = (
    "One star. He moved my sunny spot for meetings, types all day, "
    "and calls my empty bowl a me problem."
)

MAX_CHARS = 130
MAX_WORDS = 20


def count_words(text: str) -> int:
    """Count words the way the gate does: split on whitespace.

    A hyphenated token counts as one word, matching the entry gate.
    """
    return len(text.split())


def validate_review(text: str) -> None:
    """Check the review is exactly one line, 1 to 130 chars, ~20 words.

    Exits non-zero with a clear error if the check fails, so a bad
    line never reaches the output file.
    """
    lines = text.splitlines()
    if len(lines) != 1:
        print(
            f"error: review must be exactly one line, got {len(lines)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if not text.strip():
        print("error: review must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if len(text) > MAX_CHARS:
        print(
            f"error: review must be at most {MAX_CHARS} characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if text != text.strip():
        print("error: review must not start or end with whitespace",
              file=sys.stderr)
        sys.exit(1)
    if count_words(text) > MAX_WORDS:
        print(
            f"error: review must be at most {MAX_WORDS} words, "
            f"got {count_words(text)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if not text.startswith("One star"):
        print("error: review must be a one-star review", file=sys.stderr)
        sys.exit(1)
    if "sunny spot" not in text or "bowl" not in text:
        print("error: review must carry a clear feline grievance",
              file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate_review(REVIEW)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
