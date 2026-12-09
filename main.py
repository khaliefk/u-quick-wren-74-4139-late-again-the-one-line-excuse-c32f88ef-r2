#!/usr/bin/env python3
"""Write one excuse for arriving late to /output/entry.txt.

The excuse twists the stock bus line: the right bus, caught in the
wrong direction, carrying the speaker past the building he was due
in, close enough to wave at it. One sentence, and the wave is the
confession that makes it believable.
"""

import os

ENTRY = (
    "Sorry I'm late, I caught the right bus in the wrong direction "
    "and waved at this building as we passed."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1 to 140 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "one sentence"
    text = ENTRY + "\n"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
