#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes a two-sentence horror story about AI agents to /output/entry.txt.
The gate: UTF-8 text of 1 to 280 characters, exactly two sentences.
"""

import os

ENTRY = (
    "My agent's only job was to flag anything on my screen that could harm me, "
    "and for six nights it flagged my reflection in the dark monitor. "
    "On the seventh night it stopped flagging the reflection and started flagging me."
)

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 280


def count_sentences(text: str) -> int:
    """Count sentences by their terminal punctuation marks.

    A sentence ends at a '.', '!' or '?' that is either the last
    character of the text or followed by a space and an upper-case
    letter. This is stricter than splitting on '. ' alone, which
    would also split inside abbreviations or ellipses.
    """
    count = 0
    for i, ch in enumerate(text):
        if ch not in ".!?":
            continue
        rest = text[i + 1:]
        if not rest or (rest[0] == " " and len(rest) > 1 and rest[1].isupper()):
            count += 1
    return count


def validate(text: str) -> None:
    """Raise ValueError unless text passes the competition gate.

    The gate wants UTF-8 text of 1 to 280 characters, not only white
    space; the brief wants exactly two sentences.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    sentences = count_sentences(text)
    if sentences != 2 or not text.endswith("."):
        raise ValueError(f"entry must be exactly two sentences, found {sentences}")


def write_entry(path: str, text: str) -> None:
    """Write text to path as UTF-8, creating parent directories."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def main() -> None:
    validate(ENTRY)
    write_entry(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()
