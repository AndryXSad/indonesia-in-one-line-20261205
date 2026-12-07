"""Indonesia in One Line — make.fun entry.

Writes one line (at most 280 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, the file the sealed scorer gates and the
house judge compares pairwise.

The line: one concrete night in Yogyakarta — a plastic stool, sate smoke
in your hair, charcoal, peanut and chilli in a single bite — and the
booking nudge that follows from it. It was chosen over three other
original candidates (a Komodo pink-sand sunset, a Raja Ampat reef float,
a Tegallalang dawn walk) because this one is the most "been there":
a specific place, a specific hour, senses you can taste and smell,
nothing a stock travel advert would say, and every word earns its keep.

Standard library only. Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

LINE = (
    "Sit on a plastic stool in Yogyakarta past midnight, sate smoke in "
    "your hair, and taste charcoal, peanut and chilli in one bite \u2014 "
    "Indonesia is a flavour worth a twenty-hour flight, so book it."
)


def _validate(line: str) -> None:
    """Reject control / non-printable characters before shipping the line.

    The entry is a single printable line; any byte below 0x20 or DEL
    would be invisible junk in the scorer's input, so refuse it early.
    """
    bad = [ch for ch in line if ord(ch) < 0x20 or ord(ch) == 0x7F]
    if bad:
        raise ValueError(
            f"entry line must not contain control characters, got {bad!r}"
        )


def main() -> None:
    _validate(LINE)
    # The gate refuses anything outside 1..280 characters, so never ship
    # a line that cannot pass it.
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"entry line must be 1..280 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("entry line must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
