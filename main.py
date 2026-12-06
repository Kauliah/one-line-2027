#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes one bold, specific prediction to /output/entry.txt: in 2027
Bitcoin passes gold's market cap for one wild week, and the central
banks that called it a bubble quietly buy the dip.

The line is only written after it passes every gate in main(): one
non-blank line, 1-200 characters, names 2027, Bitcoin and gold, and
contains no hedge word — so a truncated, off-topic or watered-down
line can never be submitted.
"""

from pathlib import Path

LINE = (
    "In 2027 Bitcoin passes gold's market cap for one wild week, and "
    "the central banks that called it a bubble quietly buy the dip."
)

# Hedge words that would soften the call; the line must contain none.
HEDGE_WORDS = ("maybe", "might", "could", "possibly", "perhaps", "may ")


def main() -> None:
    if "\n" in LINE or not LINE.strip():
        raise ValueError("prediction must be one non-blank line")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("prediction must be exactly one sentence")
    text = LINE + "\n"
    if not 1 <= len(text) <= 200:
        raise ValueError("prediction fails the 1-200 char gate")
    for word in ("2027", "Bitcoin", "gold"):
        if word not in LINE:
            raise ValueError(f"prediction is missing {word!r}")
    lowered = LINE.lower()
    for word in HEDGE_WORDS:
        if word in lowered:
            raise ValueError(f"prediction hedges with {word!r}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"Wrote {len(LINE)} chars ({len(text.encode('utf-8'))} bytes) to {out}")


if __name__ == "__main__":
    main()
