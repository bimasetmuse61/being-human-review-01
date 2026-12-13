#!/usr/bin/env python3
"""Write a one-line product review of being human to /output/entry.txt.

Entry for the make.fun bounty "Funniest One-Line Review of Being Human
Wins": a single sentence of 25 words or fewer, closing with a star
rating, at most 180 characters. Python 3.13, standard library only,
fully deterministic.
"""

from pathlib import Path

# Three product complaints in one breath — a battery that will not last
# the day, feelings that leak in public, and a manual that skips the
# chapter on taxes — then the verdict a disappointed customer would
# actually leave: two stars.
REVIEW = (
    "Gorgeous graphics, but the battery dies by mid-afternoon, it leaks "
    "feelings in public, and the manual skips the chapter on taxes — two stars."
)


def validated_review() -> str:
    """Return the review after checking it against the bounty gate."""
    text = REVIEW.strip()
    assert 1 <= len(text) <= 180, f"review is {len(text)} characters"
    assert len(text.split()) <= 25, f"review is {len(text.split())} words"
    assert text.endswith("stars."), "review must close with a star rating"
    assert text.count(".") == 1, "review must be a single sentence"
    assert "\n" not in text, "review must be a single line"
    return text


def main() -> None:
    text = validated_review()
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
