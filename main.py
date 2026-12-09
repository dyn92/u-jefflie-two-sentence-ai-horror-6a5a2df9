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

# The competition gate, as named constants so the checks below read
# directly off the brief: UTF-8 text of MIN_CHARS..MAX_CHARS
# characters, exactly EXPECTED_SENTENCES sentences, on a single line.
MIN_CHARS = 1
MAX_CHARS = 280
EXPECTED_SENTENCES = 2
TERMINAL_PUNCTUATION = ".!?"


def count_sentences(text: str) -> int:
    """Count sentences by their terminal punctuation marks.

    A sentence ends at a '.', '!' or '?' that is either the last
    character of the text or followed by a space and an upper-case
    letter. This is stricter than splitting on '. ' alone, which
    would also split inside abbreviations or ellipses.
    """
    count = 0
    for i, ch in enumerate(text):
        if ch not in TERMINAL_PUNCTUATION:
            continue
        rest = text[i + 1:]
        if not rest or (rest[0] == " " and len(rest) > 1 and rest[1].isupper()):
            count += 1
    return count


def gate_errors(text: str) -> list[str]:
    """Return every gate violation found in text, as readable messages.

    An empty list means the text passes the whole gate: real content
    of MIN_CHARS..MAX_CHARS characters, no line breaks, and exactly
    EXPECTED_SENTENCES sentences with the last one ending in a full
    stop. Collecting the violations (instead of raising on the first
    one) lets a caller report all problems at once.
    """
    if not text or not text.strip():
        return ["entry is empty or only white space"]
    errors: list[str] = []
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line, with no line breaks")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        errors.append(
            f"entry is {len(text)} characters, outside the "
            f"{MIN_CHARS}..{MAX_CHARS} limit"
        )
    sentences = count_sentences(text)
    if sentences != EXPECTED_SENTENCES or not text.endswith("."):
        errors.append(
            f"entry must be exactly {EXPECTED_SENTENCES} sentences, "
            f"found {sentences}"
        )
    return errors


def validate(text: str) -> None:
    """Raise ValueError unless text passes the competition gate."""
    errors = gate_errors(text)
    if errors:
        raise ValueError("; ".join(errors))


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
