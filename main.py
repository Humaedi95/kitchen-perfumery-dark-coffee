"""Write an original DIY perfume recipe inspired by Black Opium notes."""

import os

RECIPE = """Kitchen Perfumery: Dark Coffee Vanilla
Original 30.00 g batch (20% concentrate), inspired by Black Opium, not its formula.
g: perfumer's alcohol 24.00; vanilla absolute 1.65; coffee CO2/absolute 1.50; cedarwood oil 0.60; patchouli oil 0.45; jasmine absolute 0.45; orange blossom absolute 0.35; pear accord 0.30; pink pepper oil 0.15; dipropylene glycol 0.55.
Coffee:vanilla 1.50:1.65, so bitter roast leads, not cafe sweetness; pear/pink pepper only lift, florals sheer, patchouli/cedar ground, no swamp.
Mix: weigh DPG with thick absolutes, warm briefly in a bain-marie till dissolved. Add patchouli/cedar, then jasmine/orange blossom, then pear/pink pepper; stir in alcohol slowly.
Macerate cool/dark 14 days, shaking daily week one. Chill, paper-filter, spray-bottle, cure 7 more days.
Safety: cosmetic-grade only; obey IFRA limits (reduce if lower). Patch-test inner elbow 24-48 h; avoid eyes/broken skin/flame; stop if irritated.
"""


def main() -> None:
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
