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


def validate(text: str) -> None:
    """Raise ValueError unless text passes the competition gate.

    The gate wants UTF-8 text of 1 to 280 characters, not only white
    space; the brief wants exactly two sentences.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    sentences = [part for part in text.split(". ") if part.strip()]
    if len(sentences) != 2 or not text.endswith("."):
        raise ValueError(f"entry must be exactly two sentences, found {len(sentences)}")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
