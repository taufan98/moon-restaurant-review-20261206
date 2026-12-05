"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon to /output/entry.txt.
The sentence is a fixed, hand-written review (229 characters, one sentence):
a verdict, a complaint, a recommendation, the atmosphere, and the bill.
"""

import os

SENTENCE = (
    "Earthrise through the dome earns four stars, but the regolith risotto "
    "crunches like gravel, the waiter floated off mid-order, and at $4,000 "
    "a head plus an oxygen surcharge I'd still rebook \u2014 nowhere else "
    "serves silence this well."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240, f"sentence is {len(SENTENCE)} chars"
    assert SENTENCE.count(".") == 1, "must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
