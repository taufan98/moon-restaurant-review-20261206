"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon to /output/entry.txt.
The sentence is a fixed, hand-written review (238 characters, one sentence):
a verdict, a complaint, a recommendation, the atmosphere, and the bill.
"""

import os

SENTENCE = (
    "Earthrise through the dome earns four stars, but the regolith risotto "
    "crunches like gravel, the waiter floated off mid-order, and at $4,000 "
    "a head plus an oxygen surcharge I'd still rebook \u2014 nowhere else "
    "on Earth serves silence this well."
)


def validate(sentence: str) -> None:
    """Check the bounty gate: one sentence, 1-240 characters."""
    if not 1 <= len(sentence) <= 240:
        raise ValueError(f"sentence is {len(sentence)} chars, must be 1-240")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("must be exactly one sentence ending in a period")


def main() -> None:
    validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
