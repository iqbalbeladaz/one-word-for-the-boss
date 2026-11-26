#!/usr/bin/env python3
"""One Word for the Boss — entry program.

Writes one word to /output/entry.txt: the word that describes the boss.
Deterministic: the same bytes on every run, no input, no randomness,
no network.

The word: "ghost". The boss who is never there — ghosts your messages,
skips the meeting, vanishes when a decision is needed — yet somehow still
haunts every corner of your working day. One word, two hauntings at once:
absent and everywhere. It is the sort of word a person actually uses
about the one they report to ("my boss is a ghost"), it is funny with no
caption and no context, and it is true of bosses everywhere. Five letters
also helps on the tie-break: a smaller text wins an exact tie.
"""

from pathlib import Path

ENTRY = "ghost\n"

# The gate: /output/entry.txt must be UTF-8 text of 1 to 30 characters,
# not only white space, and a single word. Refuse to write anything that
# would fail it. The judge compares single words, so the word must be
# plain letters only — no spaces, no punctuation, no explanation.
assert 1 <= len(ENTRY.strip()) <= 30, "entry must be 1-30 characters"
assert ENTRY.strip(), "entry must not be only white space"
assert len(ENTRY.strip().split()) == 1, "entry must be a single word"
assert ENTRY.strip().isalpha(), "entry must be plain letters only"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    # Verify the bytes on disk are exactly the entry: a silent short write
    # would hand the judge a different word, and there is no second chance
    # once the entry is graded.
    assert out.read_text(encoding="utf-8") == ENTRY, "entry.txt mismatch"


if __name__ == "__main__":
    main()
