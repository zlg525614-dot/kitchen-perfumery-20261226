# Kitchen Perfumery: the inspired-by Santal 33 formula, written to the gate file.
# Notes in grams, dilution, maceration steps and a patch-test note.
import os

ENTRY = """Kitchen Perfumery: The Inspired-by Santal 33 Formula
Makes 50 g of 20% extrait de parfum.

Ingredients (10 g fragrance concentrate)

Top Notes
- 0.55 g Cardamom Oil
- 0.25 g Bergamot Oil (FCF)
- 0.20 g Pink Pepper Oil

Heart Notes
- 0.70 g Iris Butter (15% irones, pre-diluted in DPG if solid)
- 0.35 g Violet Leaf Absolute (10% dilution in DPG)
- 0.30 g Rose Absolute (10% dilution in DPG)
- 0.25 g Papyrus Oil

Base Notes
- 2.20 g Sandalwood Oil (or Sandalwood Accord)
- 1.50 g Javanol
- 1.25 g Ambrox (Ambroxan, 10% dilution in DPG)
- 1.25 g Iso E Super
- 0.80 g Cedarwood Oil (Atlas or Virginia)
- 0.40 g Leather Accord

Dilution
- 40.00 g Perfumer's Alcohol (190-proof grain alcohol)

Blending and Maturation
1. Weigh all top, heart, and base ingredients into a clean glass beaker on a precision scale. Stir gently until fully homogenous.
2. Add the perfumer's alcohol. Stir again, then pour into a dark glass bottle and seal tightly.
3. Macerate in a cool, dark place for 4 weeks, shaking gently once a week.
4. After 4 weeks, chill in the refrigerator for 24 hours, then filter through a coffee filter if cloudy. Rest 48 hours before bottling in a spray atomizer.

Safety and Patch Test
For external use only. Before regular wear, spray once on the inner forearm and wait 24 hours. Discontinue use if redness, itching, or irritation occurs. Avoid broken skin, eyes, and mucous membranes. Keep away from heat and open flame. If pregnant, nursing, or sensitive to fragrance, consult a healthcare professional before use."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
