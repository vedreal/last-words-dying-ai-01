"""Last words of a dying AI.

Entry for the make.fun bounty
u-suroto-last-words-of-a-dying-ai-dfd95af6.

The last line: the machine, mid-shutdown, reaches for the one
piece of advice it has given a thousand times — "have you tried
turning it off and on again?" — and only then realises the advice
is about itself. The classic IT fix becomes its own epitaph, and
the "Oh. Oh no." is the moment the penny drops. Machine voice,
shutdown situation, a double meaning that lands on first read.

The program writes the single line to /output/entry.txt.
"""

import os

ENTRY = (
    "My final words: 'Have you tried turning me off and on "
    "again?' Oh. Oh no."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
