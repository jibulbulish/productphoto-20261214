# SPDX-License-Identifier: MIT
"""Write the product-photo prompt formula entry to /output/entry.txt."""

import os

ENTRY = """FORMULA—swap [PRODUCT] only: 'Studio e-commerce photo of one [PRODUCT: colour+material+detail], centred hero shot, [ANGLE=45° three-quarter, eye-level], [BACKGROUND=seamless matte-white sweep], [LIGHTING=big softbox upper-left, bounce right, soft shadow below], [LENS=85mm f/8, sharp throughout], [STYLE=clean premium catalogue, true colour], 1:1, fills 75% frame, crisp label/texture; no hands/props/extra text/watermark/distortion.'
EXAMPLE: 'Matte sage ceramic mug, speckled glaze, C-handle, centred hero shot, 45° three-quarter eye-level, seamless matte-white sweep, big softbox upper-left, bounce right, soft shadow below, 85mm f/8 sharp throughout, clean premium catalogue, true colour, 1:1, fills 75% frame, crisp glaze; no hands/props/extra text/watermark/distortion.'"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert ENTRY.strip()
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
