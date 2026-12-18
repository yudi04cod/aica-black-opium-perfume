"""Kitchen Perfumery entry: a beginner DIY perfume recipe inspired by the
publicly known notes of Black Opium (black coffee, vanilla, jasmine,
orange blossom, pear, pink pepper, patchouli, cedar).

Writes the recipe text (<= 1000 characters, UTF-8) to /output/entry.txt.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

RECIPE = """Black Opium-Inspired Perfume (30 g, about 15% fragrance)

Weigh on a 0.01 g kitchen scale into a clean glass bottle (warm thick absolutes in your hand first):
Base: vanilla absolute 1.00 g, cedarwood essential oil 0.90 g, patchouli essential oil 0.40 g.
Heart: coffee CO2 extract 0.80 g, jasmine absolute 0.50 g.
Top: orange blossom absolute 0.50 g, pink pepper essential oil 0.30 g, isoamyl acetate (pear note; strong, do not exceed) 0.10 g.
Fragrance total 4.50 g. Add perfumer's alcohol (96% ethanol) to 30.00 g total (25.50 g).

Method: Pour in half the alcohol, add base, then heart, then top notes. Add the rest, cap, and shake until dissolved. Macerate 3-4 weeks somewhere cool and dark, shaking every few days. Filter through a plain coffee filter into a spray bottle; rest 3-5 days before use.

Safety: Flammable - keep from flames, heat, eyes, and children. Patch test: spray a little on the inner elbow, wait 24 hours, and skip it if it itches or reddens. Avoid broken skin.
"""


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
