"""Entry for the make.fun bounty "One Word for Your Wi-Fi Speed Right Now".

The brief: one unforgettable English word for your current Wi-Fi speed,
followed by a punchy note of at most 8 words / 100 characters, with the
whole line capped at 180 characters.

Why "Ghosting" works: the signal bars say the relationship is going
somewhere, yet nothing ever comes back. That is not a slow connection,
that is being left on read by your own router. The note sets the scene
in six words -- bars present, replies absent -- and "classic
situationship" lands the punchline by naming the undefined, non-committal
arrangement every reader has had with a network (or a person) like this.

This program only has to emit that one line, so most of its code is a
small self-check: it verifies every stated limit before writing, which
means a careless future edit fails loudly here instead of failing the
competition's format gate later. Standard library only.
"""

import os

# The single word the whole entry hangs on. It must stay one token:
# the comedy depends on it arriving alone, like a message never answered.
HEADLINE_WORD = "Ghosting"

# The supporting note. Six words, well inside the eight-word allowance,
# so there is no padding between the setup and the punchline.
NOTE = "Three bars, zero replies, classic situationship."

# An em dash separates headline from note: a pause long enough to feel
# the buffering, short enough to keep the line snappy.
SEPARATOR = " — "

# Competition limits, named so the self-check below reads like the rules.
MAX_NOTE_WORDS = 8
MAX_NOTE_CHARS = 100
MAX_TOTAL_CHARS = 180


def build_entry() -> str:
    """Assemble the entry line from its two parts."""
    return f"{HEADLINE_WORD}{SEPARATOR}{NOTE}"


def check_limits(entry: str) -> None:
    """Raise ValueError if the entry breaks any competition limit.

    Checks, in the order the brief states them: the headline is exactly
    one word, the note stays within its word and character budgets, and
    the complete line fits the overall character cap.
    """
    if len(HEADLINE_WORD.split()) != 1 or not HEADLINE_WORD.isalpha():
        raise ValueError(f"headline must be one plain word, got: {HEADLINE_WORD!r}")

    # The deliverable is a single clean line: no stray edge whitespace
    # and no embedded newline that could split it into two entries.
    if entry != entry.strip() or "\n" in entry or "\r" in entry:
        raise ValueError(f"entry must be one trimmed line, got: {entry!r}")

    note_words = len(NOTE.split())
    if note_words > MAX_NOTE_WORDS:
        raise ValueError(f"note has {note_words} words, limit is {MAX_NOTE_WORDS}")

    if len(NOTE) > MAX_NOTE_CHARS:
        raise ValueError(f"note has {len(NOTE)} chars, limit is {MAX_NOTE_CHARS}")

    if len(entry) > MAX_TOTAL_CHARS:
        raise ValueError(f"entry has {len(entry)} chars, limit is {MAX_TOTAL_CHARS}")


def main() -> None:
    """Validate the entry, then write it to entry.txt in the output dir."""
    entry = build_entry()
    check_limits(entry)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
