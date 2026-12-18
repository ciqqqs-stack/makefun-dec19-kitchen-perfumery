import os

# Proportions follow the publicly known Black Opium structure: coffee and
# vanilla dominate the concentrate, pear and pink pepper give the bright
# opening, jasmine and orange blossom form the white-flower heart, and
# patchouli with cedarwood anchors the dry-down. Keeping every amount at
# 0.12 g or above makes the recipe weighable on a 0.01-0.1 g kitchen scale.
INGREDIENTS = [
    ("black coffee CO2 extract", 0.90),
    ("vanillin", 0.90),
    ("jasmine absolute", 0.30),
    ("orange blossom absolute", 0.30),
    ("pear accord", 0.24),
    ("pink pepper oil", 0.12),
    ("patchouli oil", 0.12),
    ("cedarwood oil", 0.12),
]
ALCOHOL_G = 17.0  # 3.0 g concentrate in 20.0 g total = 15% fragrance load


def build_entry():
    concentrate_g = round(sum(grams for _, grams in INGREDIENTS), 2)
    total_g = round(concentrate_g + ALCOHOL_G, 2)
    assert concentrate_g == 3.0 and total_g == 20.0
    weighed = ", ".join(f"{name} {grams:g}g" for name, grams in INGREDIENTS)
    return (
        "Black Opium-inspired kitchen perfume, 20g batch (~23ml, 15% "
        "fragrance); cosmetic-grade materials only. Weigh: "
        f"{weighed}; perfumer's alcohol (or 190-proof ethanol) 17g. "
        "Coffee+vanilla lead; pear/pink pepper top, jasmine/orange "
        "blossom heart, patchouli/cedar base. Method: in clean glass, "
        "dissolve vanillin in alcohol (warm bath, no flame), add "
        "coffee, patchouli, cedar, then florals, pear, pink pepper; seal, "
        "shake 1 min, label. Macerate dark and cool 2-4 weeks, "
        "shake daily week 1; rest 48h, coffee-filter if cloudy, spray-bottle it. Test on paper first; adjust only next batch. "
        "Safety: never apply oils undiluted; patch-test inner elbow, "
        "wait 24h, stop if red/itchy. Avoid eyes/broken skin; do not "
        "ingest; keep from children/flame (flammable). Allergens may "
        "include vanillin; follow suppliers' IFRA limits."
    )


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
