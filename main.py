"""The Robots Moved In: One-Line Joke Contest entry.

Writes the one-line entry to /output/entry.txt (at most 240 characters).
"""

import os

SENTENCE = 'The kettle now gives advice, the vacuum keeps secrets, and I am the only appliance in this house without a software update.'


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240
    assert "\n" not in SENTENCE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
