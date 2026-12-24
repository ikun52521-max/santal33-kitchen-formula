"""Write a Santal-33-inspired kitchen fragrance formula.

The recipe is data, not a pasted paragraph: each note carries its
gram weight, the program checks the concentrate adds up to exactly
10.00 g and the finished text fits the 1000-character gate, then
writes it to /output/entry.txt. Dilutions in DPG are named as such
so a home perfumer can weigh every line on a kitchen scale.
"""

import os

LIMIT = 1000
TOTAL_GRAMS = 10.00

# (section, [(material, grams), ...]) in weighing order.
SECTIONS = [
    ("Top", [
        ("cardamom EO", 0.30),
        ("violet leaf absolute (10% in DPG)", 0.20),
    ]),
    ("Heart", [
        ("orris butter (15% irones)", 0.35),
        ("cypriol EO", 0.25),
        ("Atlas cedarwood EO", 0.80),
    ]),
    ("Base", [
        ("sandalwood EO", 2.40),
        ("Virginia cedarwood EO", 1.20),
        ("Iso E Super", 2.60),
        ("ambroxan (10% in DPG)", 0.50),
        ("rectified birch tar (10% in DPG)", 0.10),
        ("DPG", 1.30),
    ]),
]

METHOD = (
    "Method: weigh base first, then heart, then top into amber glass; "
    "swirl, rest 48 h, add the alcohol, and macerate 3-4 weeks cool "
    "and dark, shaking gently every few days. Chill overnight and "
    "paper-filter only if hazy."
)

SAFETY = (
    "Safety: patch-test a drop on the inner elbow for 24-48 h before "
    "wearing; stop if itching or redness appears. Keep off broken "
    "skin and away from eyes, and check the current IFRA limit for "
    "each material before scaling up."
)


def formula() -> str:
    """Render the recipe and verify weights and length."""
    total = sum(grams for _, notes in SECTIONS for _, grams in notes)
    if round(total, 2) != TOTAL_GRAMS:
        raise ValueError(f"concentrate weighs {total:.2f} g, not 10.00 g")
    lines = ["Santal-33-inspired kitchen formula (10 g concentrate)"]
    for section, notes in SECTIONS:
        weighed = "; ".join(f"{name} {grams:.2f} g" for name, grams in notes)
        lines.append(f"{section}: {weighed}.")
    lines.append(
        "Dilution: 2.00 g concentrate in 8.00 g perfumer's alcohol "
        "(20% parfum)."
    )
    lines.append(METHOD)
    lines.append(SAFETY)
    text = "\n".join(lines)
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters, over the {LIMIT} gate")
    for needed in ("Top:", "Heart:", "Base:", "Dilution:", "macerate",
                   "patch-test"):
        if needed not in text:
            raise ValueError(f"the formula is missing {needed!r}")
    return text


def main() -> None:
    text = formula()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
