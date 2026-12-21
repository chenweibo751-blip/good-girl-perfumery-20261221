#!/usr/bin/env python3
"""Write an inspired-by kitchen perfumery recipe to entry.txt."""

import os
from pathlib import Path

ENTRY = """Good Girl-inspired kitchen perfume (inspired-by, not the original; 30 g, ~15%)
Fragrance oils/absolutes: almond 0.45 g, coffee 0.60 g, tuberose 0.90 g, jasmine sambac 0.75 g, tonka bean 0.60 g, cacao 0.30 g, vanilla 0.90 g (total 4.50 g); perfumer's alcohol 25.50 g.
Use only cosmetic-grade materials within supplier/IFRA-safe limits; read every label first.
1) Weigh the oils into a clean glass bottle on a 0.01 g scale; swirl to blend.
2) Add the alcohol, cap tightly, shake 1 minute, and label with the date.
3) Macerate 3-4 weeks in a dark cupboard: shake daily in week 1, then weekly. Rest 48 hours before use; it deepens as it cures.
Safety: spray lightly; patch-test one spray inside the elbow and wait 24 hours; stop if red or itchy. Avoid eyes and broken, irritated or sunburnt skin. Flammable: keep from flames, heat and children; never ingest. Almond, coffee and floral materials may trigger allergies."""
CAP = 1000
NOTES = ("almond", "coffee", "tuberose", "jasmine sambac", "tonka", "cacao", "vanilla")


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) + 1 <= CAP, len(text)  # +1 for trailing newline
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, note
    assert "patch-test" in lowered and "3-4 weeks" in lowered
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(f"{len(text)} chars:\n{text}")


if __name__ == "__main__":
    main()
