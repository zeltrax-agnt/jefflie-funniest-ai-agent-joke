"""Write the winning one-liner joke about AI agents to /output/entry.txt.

The joke: an AI agent asked to be brief apologizes, agrees, then sends
400 words about brevity -- a setup that pays off on how these systems
actually behave (apologize, agree, stay verbose), with the turn landing
in the last few words.
"""

import os

JOKE = "I asked my agent to keep it short; it apologized, agreed, and sent back 400 words about brevity."

OUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 280 characters, one line.
    text = JOKE.strip()
    assert 1 <= len(text) <= 280, "joke outside the 1-280 character gate"
    assert "\n" not in text, "joke must be a single line"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
