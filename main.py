"""Menu Slot Studio Hero: a reusable product photo prompt formula.

Every photographic decision is a labelled slot with a short menu of
proven choices, so a seller swaps one or two words and pastes the rest
unchanged. The filled example resolves every slot for one small product.
"""

import os

FORMULA = (
    "FORMULA: Studio e-commerce photo of [PRODUCT], hero centered at 70% "
    "of a square frame, on [SURFACE: matte white acrylic/pale oak], "
    "seamless [BACKGROUND: white/soft grey], "
    "[ANGLE: straight-on/45-degree three-quarter], [LENS: 85mm, f/8], "
    "[LIGHTING: big softbox upper-left, weak fill right], soft contact "
    "shadow, true colour, sharp detail, "
    "[STYLE: clean premium catalogue]. Negative: hands, props, added "
    "text, logo, watermark, glare, blur, warped shape, cropped edges."
)

EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of a cobalt-blue insulated bottle, "
    "hero centered at 70% of a square frame, on matte white acrylic, "
    "seamless soft grey, 45-degree three-quarter, 85mm f/8, big softbox "
    "upper-left, weak fill right, soft contact shadow, true colour, "
    "sharp detail, clean premium catalogue style."
)

ENTRY = FORMULA + "\n" + EXAMPLE + "\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
