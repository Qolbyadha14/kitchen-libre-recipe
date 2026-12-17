#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Libre recipe (make.fun entry).

Deterministic, standard library only: no network, no random,
no clock, no model call. Writes one recipe text to entry.txt
in $MAKEFUN_OUTPUT_DIR (default /output).

Design (researched before building): Libre's signature is
lavender in both the top and the heart, so lavender is the
largest material overall (0.5g + 0.4g = 0.9g of 3.0g oils),
orange blossom is the second pillar, and cedar/ambergris
stay 0.1g accents. One small 20.0g bottle at 15% oils, every
amount a 0.1g step a kitchen scale can weigh, layers in
top/heart/base order, patch test last. An original
inspired-by blend, not the proprietary formula; real
ambergris is replaced by a named ambroxan-type substitute.
"""

import os
import sys

# (layer, ingredient label as printed, grams)
INGREDIENTS = [
    ("Top", "lavender oil", 0.5),
    ("Top", "mandarin", 0.3),
    ("Top", "blackcurrant bud", 0.1),
    ("Top", "petitgrain", 0.2),
    ("Heart", "lavender absolute", 0.4),
    ("Heart", "orange blossom", 0.5),
    ("Heart", "jasmine", 0.3),
    ("Base", "musk accord", 0.3),
    ("Base", "vanilla", 0.2),
    ("Base", "cedarwood", 0.1),
    ("Base", "ambergris substitute (ambroxan-type)", 0.1),
]
ALCOHOL_G = 17.0
TOTAL_G = 20.0

ENTRY = (
    "Libre-inspired kitchen blend (20g, not the original formula): "
    "Top: lavender oil 0.5g, mandarin 0.3g, blackcurrant bud 0.1g, "
    "petitgrain 0.2g. Heart: lavender absolute 0.4g, orange blossom "
    "0.5g, jasmine 0.3g. Base: musk accord 0.3g, vanilla 0.2g, "
    "cedarwood 0.1g, ambergris substitute (ambroxan-type) 0.1g. "
    "Add perfumer's alcohol 17.0g (3.0g oils, 15%). "
    "1) Tare an amber spray bottle on a 0.1g scale; add alcohol. "
    "2) Weigh in base, heart, then top, swirling after each. "
    "3) Cap, shake gently 30 seconds. Label and date it. "
    "4) Macerate 10 days in a dark cupboard, shaking daily for "
    "3 days, until lavender softens into orange blossom over "
    "vanilla-musk. 5) If cloudy, coffee-filter and rest 2 days. "
    "Patch test first: dab inside one elbow, wait 24 hours, and "
    "skip it if skin itches or reddens."
)


def validate(entry):
    """Fail loudly if the recipe breaks gate or formula rules."""
    if not 1 <= len(entry) <= 800:
        raise ValueError("entry must be 1-800 characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    entry.encode("utf-8")  # gate requires UTF-8 text

    oils = round(sum(g for _, _, g in INGREDIENTS), 10)
    if oils != 3.0 or round(oils + ALCOHOL_G, 10) != TOTAL_G:
        raise ValueError("oils + alcohol must total 20.0g")
    if round(oils / TOTAL_G * 100) != 15:
        raise ValueError("concentration must be 15%")
    for layer, label, grams in INGREDIENTS:
        if round(grams * 10) != grams * 10:
            raise ValueError("amounts must be weighable in 0.1g steps")
        if f"{label} {grams:.1f}g" not in entry:
            raise ValueError(f"missing gram amount for {label}")
    if "perfumer's alcohol 17.0g" not in entry:
        raise ValueError("alcohol amount missing")

    layer_totals = {
        layer: round(sum(g for lay, _, g in INGREDIENTS if lay == layer), 10)
        for layer in ("Top", "Heart", "Base")
    }
    if layer_totals != {"Top": 1.1, "Heart": 1.2, "Base": 0.7}:
        raise ValueError("layer ratio must stay 1.1 : 1.2 : 0.7 grams")

    lavender = sum(g for _, label, g in INGREDIENTS
                   if label.startswith("lavender"))
    if round(lavender, 10) != 0.9 or lavender <= max(
            g for _, label, g in INGREDIENTS
            if not label.startswith("lavender")) + 0.3:
        raise ValueError("lavender must dominate the blend")

    markers = ["Top:", "Heart:", "Base:", "1)", "2)", "3)", "4)",
               "5)", "Patch test"]
    positions = [entry.index(m) for m in markers]
    if positions != sorted(positions):
        raise ValueError("layers, steps, patch test out of order")
    if not entry.endswith("reddens."):
        raise ValueError("patch-test note must close the recipe")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
