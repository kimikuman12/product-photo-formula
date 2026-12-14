#!/usr/bin/env python3
"""Product Photo Prompt Formula — make.fun micro entry.

Writes the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to ./out/entry.txt when the env var is unset.
"""
import os
from pathlib import Path

ENTRY = """FORMULA: [PRODUCT] on [BACKGROUND], [LIGHTING], shot at [ANGLE] with [LENS], [STYLE], ultra-sharp, true color, no props stealing focus.
Slots: PRODUCT=name+material+color; BACKGROUND=plain surface matching brand; LIGHTING=soft window left, soft shadow right, no harsh flash; ANGLE=45° hero or flat-lay top-down; LENS=85mm f/2.8 (phone: 2x portrait); STYLE=minimal premium / rustic handmade / bold pop.
EXAMPLE: Matte black ceramic mug on warm oak, soft window light from left, 45° hero angle, 85mm f/2.8, minimal premium, steam curling, sharp logo, true color.
REUSE: Swap only PRODUCT + BACKGROUND + STYLE; keep light, angle, lens fixed for a consistent shop grid. Shoot: clean lens, tap-focus logo, leave negative space for text."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
