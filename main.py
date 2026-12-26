# Kitchen Perfumery: the inspired-by Santal 33 formula, written to the gate file.
# Compact notes in grams, dilution, maceration steps and a patch-test note.
import os

ENTRY = """Kitchen Perfumery: Inspired-by Santal 33 Formula

Top (1.00g): cardamom oil 0.55, bergamot FCF 0.25, pink pepper oil 0.20.
Heart (1.60g): orris butter 0.70, violet leaf absolute (10%) 0.35, rose absolute (10%) 0.30, papyrus oil 0.25.
Base (7.40g): sandalwood oil 2.20, Javanol 1.50, Ambrox (10%) 1.25, Iso E Super 1.25, cedarwood oil 0.80, leather accord 0.40.
Alcohol: 40.00g.

Method: Weigh and blend the 10g concentrate. Add 40g perfumer's alcohol for 50g total (20% dilution). Pour into a dark glass bottle. Macerate in a cool, dark place for 4 weeks, shaking weekly. Chill 24 hours, filter, rest 48 hours, then bottle in a spray.

Safety: External use only. Patch test on inner arm for 24 hours; discontinue if redness or itching occurs. Avoid broken skin, eyes, and mucous membranes. Keep away from flames. If pregnant, nursing, or sensitive, consult a doctor."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
