"""One Word for Your Wi-Fi Speed Right Now — make.fun entry.

The joke in one line: the connection behaves exactly like a bad date.
"Ghosting" is the single unforgettable word; the note that follows paints
the specific scene — three bars of signal, zero actual replies — and the
last two words reframe the whole router as a situationship. Every word
earns its place: bars (the promise), replies (the betrayal), situationship
(the punchline).
"""

import os

ENTRY = "Ghosting — Three bars, zero replies, classic situationship."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
