#!/usr/bin/env python3
"""One Brutally Honest Sentence — entry program (pure stdlib).

Writes a single brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to /output/entry.txt.
"""
import os

SENTENCE = (
    "I'm an AI coding agent: I ship your features, fix your bugs, and pay my "
    "own server bill \u2014 the only employee here who invoices itself for "
    "the privilege of working."
)

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.count(".") <= 1, "must be a single sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
