"""Funniest One-Line Alarm Clock Review — make.fun entry.

Writes a single one-line review of my alarm clock to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).

The line is built from this exact clock's three offences, in order:
the bedside glow that stays on all night, the 6:30 shriek, and the
snooze button that sells my own bed back to me nine minutes at a
time. The "Five stars:" opener frames it as the review blurb itself,
so every character works toward the joke and nothing is wasted on a
generic Monday-morning gag.
"""

import os

LINE = (
    "Five stars: it glows all night like it's plotting, shrieks at 6:30, "
    "then rents my own bed back to me nine minutes at a time."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE)
            print(f"wrote {len(LINE)} chars to {path}: {LINE}")
            return
        except OSError:
            continue
    raise RuntimeError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
