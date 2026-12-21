"""Good Girl-inspired kitchen perfumery recipe entry.

Writes a deterministic, safety-conscious 30 g spray recipe (15% fragrance
load, inspired by public notes only -- not the original formula) to
``/output/entry.txt`` with no trailing newline.

Standard library only; no network, randomness, or external input.
"""

import os

ENTRY = "Good Girl-inspired spray: 30 g, 15% fragrance, public notes only, not the original formula.\nWeigh on a 0.1 g kitchen scale into clean glass, taring between additions. Use cosmetic-grade, alcohol-soluble materials and check supplier skin-use limits at this dilution.\nBright heart: tuberose absolute 0.9 g, jasmine sambac absolute 0.8 g.\nMiddle: coffee absolute 0.6 g, cacao absolute 0.4 g.\nSweet base: almond fragrance oil 0.7 g, tonka bean absolute 0.5 g, vanilla absolute 0.6 g.\nAdd perfumer's alcohol 25.5 g (30.0 g total). Cap, swirl 1 minute, then macerate 3 weeks cool and dark, swirling daily in week one. Filter through a coffee filter if sediment forms, rest 48 hours, bottle.\nPatch-test one drop on inner elbow; wait 24 hours before wider use. Wash off if red/itchy; never apply undiluted; avoid eyes/broken skin; flammable — keep from flames/children."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000
EXPECTED_LINES = 7


def validate(entry: str) -> None:
    """Raise ValueError unless *entry* is non-empty, within the character
    limit, and has exactly the expected number of lines."""
    if not entry or not entry.strip():
        raise ValueError("entry must be non-empty")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    split_lines = entry.split("\n")
    if len(split_lines) != EXPECTED_LINES:
        raise ValueError(
            f"entry has {len(split_lines)} lines, expected {EXPECTED_LINES}"
        )
    if any(not line.strip() for line in split_lines):
        raise ValueError("entry must not contain blank lines")


def main() -> None:
    """Validate the recipe text, then write it exactly (no trailing
    newline) to /output/entry.txt, creating the directory if needed."""
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
