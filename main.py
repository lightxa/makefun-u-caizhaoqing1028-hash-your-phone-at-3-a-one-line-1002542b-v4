#!/usr/bin/env python3
"""Write one original one-line comedy entry for a phone at 3% battery.

The joke: the owner enables hotspot sharing while the phone is dying,
so the phone frames it as organ donation before death.
"""

from pathlib import Path

ENTRY = (
    "You turned on my hotspot for your friend at 3%: "
    "bold move, donating my organs before I'm even dead."
)
MAX_CHARS = 140


def validate(entry: str) -> str:
    """Return entry if it satisfies the contest constraints."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    if "3%" not in entry:
        raise ValueError("entry must mention 3%")
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending with a period")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output = Path(__file__).resolve().parent / "output" / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(f"({len(entry)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
