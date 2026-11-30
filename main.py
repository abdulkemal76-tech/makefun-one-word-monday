#!/usr/bin/env python3
"""One Word Monday -- make.fun bounty u-aldy998-one-word-monday-5ee29a92.

Writes exactly one word to /output/entry.txt: the single word that sums
up the entrant's Monday.

The word: "Mondaze".

Why this word, against the judge's brief:

* It is one word about a Monday, and it carries Monday inside it --
  "Mon", the head of Monday itself, so no reader has to work out what
  day it is about.
* It lands the feeling at once: a daze. Monday morning is not a
  decision or a mood you choose, it is the fog you walk around in
  until the coffee kicks in -- the 6 a.m. alarm, the commute on
  autopilot, the first meeting you attend while still half asleep.
  Everybody knows that daze the moment they hear the word.
* It is fresh, not the first obvious word: not "tired", not "coffee",
  not "ugh". It is a coinage a reader has not heard a hundred times.
* It carries wit: the pun is the joke, and it is warm rather than
  bitter -- a daze is something you drift out of, not something that
  defeats you.
* It works on its own, with nothing around it to help: "Mondaze"
  needs no explanation, no caption, no second word.
"""

import os

# The two halves of the chosen word.
DAY_HEAD = "Mon"     # Monday, shortened to its first syllable.
FEELING = "daze"     # The fog a Monday morning is lived in.
EXPECTED = "Mondaze"  # The word the halves must compose, checked below.

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate allows 1 to 16 characters, not only whitespace.
MAX_CHARS = 16


def compose_word() -> str:
    """Build the entry word from its two halves."""
    word = DAY_HEAD + FEELING
    if word != EXPECTED:
        raise ValueError("composed word does not match the chosen word")
    return word


def check_word(word: str) -> None:
    """Enforce the gate's shape: one word, 1-16 characters, no spaces."""
    if not word:
        raise ValueError("entry word is empty")
    if word.strip() != word or " " in word or "\t" in word or "\n" in word:
        raise ValueError("entry must be a single word with no whitespace")
    if len(word) > MAX_CHARS:
        raise ValueError("entry is longer than the 16-character gate")
    if not word.isalpha():
        raise ValueError("entry must be alphabetic")
    if not word.startswith(DAY_HEAD):
        # The word must carry Monday inside it, not just describe a mood.
        raise ValueError("entry word must start with Monday's head")


def main() -> None:
    """Write the single word to the output file, then read it back."""
    word = compose_word()
    check_word(word)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # One trailing newline: the scorer reads the text, and a single
    # line ending is the plain-text convention for the file.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(word + "\n")
    # Read-back: the file on disk must hold exactly the chosen word.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        stored = handle.read().strip()
    if stored != word:
        raise ValueError("output file does not hold the chosen word")
    print("wrote entry:", word)


if __name__ == "__main__":
    main()
