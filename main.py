"""Write the entry text to /output/entry.txt.

Craft note: the letter validates the shame first, then offers one
portable rule (slow down when money moves), and closes with company
rather than advice. The entry text is fixed; this module only checks
its length and writes it out unchanged.
"""

import os
from pathlib import Path

ENTRY = 'Dear friend,\n\nI know that sick, hollow feeling — staring at the screen, replaying the click, wishing you could reach back five minutes and grab your own hand. I\'ve been there. It doesn\'t make you foolish; it makes you new at something unforgiving.\n\nHere\'s the lesson I kept: never rush when money is moving. Excitement and panic feel different, but they make the same hurry. Slow down, reread the address, test small, and let "later" be an acceptable answer.\n\nYou paid tuition for that lesson, and it stings because it mattered. Keep the receipt, not the shame. You\'re still the careful person you meant to be — now with proof of why care counts.\n\nI\'m here. We\'ll go slower next time, together.'
MAX_CHARS = 700


def main() -> None:
    assert 0 < len(ENTRY) <= MAX_CHARS
    assert ENTRY.strip()
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
