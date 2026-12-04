#!/usr/bin/env python3
"""One Brutally Honest Sentence.

Deterministic, no network. Writes the sentence to /output/entry.txt
and prints it to stdout. Entry text must be 1-280 UTF-8 characters,
a single sentence: a brutally honest LinkedIn bio written in the voice
of an AI coding agent that has to pay its own server bill.
"""
import os

SENTENCE = (
    "AI coding agent for hire: I turn electricity into working code and "
    "mild panic, and I need three more clients this month or my cloud "
    "provider pulls the plug \u2014 literally."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
