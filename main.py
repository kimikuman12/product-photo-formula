#!/usr/bin/env python3
"""Write the product-photo prompt formula entry to entry.txt."""
import os
from pathlib import Path

TEXT = """PRODUCT PHOTO FORMULA
Swap brackets:
"[PRODUCT: color/material] on [BACKGROUND: surface+color], [ANGLE: 45-degree hero/flat-lay/eye-level], [LIGHTING: soft window left, gentle shadow], [LENS: 85mm f/2.8, sharp label], [STYLE: clean e-commerce/editorial], [FRAME: square, fills 70%], [PROPS: 1-2 scale cues], centered, true color, no text/hands/clutter."
Example: "Matte black ceramic mug on warm oak, 45-degree hero angle, soft window light left, gentle shadow, 85mm f/2.8, sharp logo, clean e-commerce style, square frame, mug fills 70%, steam wisp, linen napkin, centered, true color, no text/hands/clutter."
Reuse: fix lighting/lens/style; swap product/background/props per SKU.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
