"""The Robots Moved In: One-Line Joke Contest entry.

Writes the one-line entry to /output/entry.txt (at most 240 characters).
"""

import os

# Judging favours funny and on-theme: two personified appliances set up the
# reversal that the human is the only un-upgraded appliance in the house.
MAX_CHARS = 240
SENTENCE = 'The kettle now gives advice, the vacuum keeps secrets, and I am the only appliance in this house without a software update.'


def validate(sentence: str) -> str:
    """Enforce the gate: one non-empty line within the character cap."""
    assert sentence == sentence.strip(), "entry must not have outer whitespace"
    assert 1 <= len(sentence) <= MAX_CHARS
    assert "\n" not in sentence and "\r" not in sentence
    return sentence


def main() -> None:
    entry = validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == entry, "written entry must read back unchanged"


if __name__ == "__main__":
    main()
