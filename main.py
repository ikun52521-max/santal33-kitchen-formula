"""A kitchen-bench fragrance in the spirit of Santal 33.

Sandalwood and cedar carry the base, orris and cypriol give the
papery heart, and cardamom with violet leaf lifts the opening.
Every material is weighed in grams into a 10.00 g concentrate;
pre-dilutions in DPG are labelled so nothing has to be guessed
at the scale. The program verifies the weights, the dilution
arithmetic and the 1000-character gate before writing the
formula to /output/entry.txt.
"""

import os

GATE = 1000
BATCH_GRAMS = 10.00
CONCENTRATE_GRAMS = 2.00
ALCOHOL_GRAMS = 8.00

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
    "Method: tare the amber bottle, weigh base, heart, then top; "
    "cap and swirl until clear, rest 48 h, stir in the alcohol, "
    "then macerate 3-4 weeks in a cool dark cupboard, rolling the "
    "bottle gently every few days. Chill overnight; paper-filter "
    "only if a haze remains."
)

SAFETY = (
    "Safety: patch-test one drop inside the elbow and wait 24-48 h; "
    "wash off and skip the batch if itching or redness starts. "
    "Keep off broken skin and away from eyes, store away from "
    "flame, and confirm each material against the current IFRA "
    "limits before making a larger batch."
)


def batch_total() -> float:
    """Sum every weighed note in the concentrate."""
    return sum(grams for _, notes in SECTIONS for _, grams in notes)


def strength_percent() -> float:
    """Concentrate share of the finished parfum, as a percent."""
    whole = CONCENTRATE_GRAMS + ALCOHOL_GRAMS
    return 100.0 * CONCENTRATE_GRAMS / whole


def formula() -> str:
    """Render the recipe after checking weights and dilution."""
    total = batch_total()
    if round(total, 2) != BATCH_GRAMS:
        raise ValueError(f"batch is {total:.2f} g, expected 10.00 g")
    if round(strength_percent(), 1) != 20.0:
        raise ValueError("dilution no longer makes a 20% parfum")
    lines = ["Santal-33-inspired kitchen formula (10 g concentrate)"]
    for section, notes in SECTIONS:
        share = 100.0 * sum(g for _, g in notes) / total
        weighed = "; ".join(f"{name} {grams:.2f} g" for name, grams in notes)
        lines.append(f"{section} ({share:.0f}%): {weighed}.")
    lines.append(
        f"Dilution: {CONCENTRATE_GRAMS:.2f} g concentrate in "
        f"{ALCOHOL_GRAMS:.2f} g perfumer's alcohol "
        f"({strength_percent():.0f}% parfum)."
    )
    lines.append(METHOD)
    lines.append(SAFETY)
    text = "\n".join(lines)
    if len(text) > GATE:
        raise ValueError(f"{len(text)} characters, over the {GATE} gate")
    for needed in ("Top", "Heart", "Base", "Dilution:", "macerate",
                   "patch-test"):
        if needed not in text:
            raise ValueError(f"the formula is missing {needed!r}")
    return text


def main() -> None:
    """Write the checked formula, world-readable."""
    rendered = formula()
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as sink:
        sink.write(rendered + "\n")
    os.chmod(target, 0o644)
    print(f"formula ({len(rendered)} chars) -> {target}")


if __name__ == "__main__":
    main()
