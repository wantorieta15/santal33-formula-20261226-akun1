"""Kitchen Perfumery: Inspired-by Santal 33 formula entry generator.

Writes the fixed entry.txt for the make.fun bounty
"Kitchen Perfumery: The Inspired-by Santal 33 Formula".
Deterministic, standard library only, no network.
"""

import os

ENTRY = """Kitchen Perfumery: Inspired-by Santal 33 (100 g EDP batch)
Fragrance oils 18.0 g (18% EDP) + perfumer's alcohol 82.0 g.
Top (2.0 g): cardamom 2.0 g; fresh green spice.
Heart (4.0 g): iris 2.6 g, violet 1.4 g; cool petals.
Base (12.0 g): sandalwood 6.0 g, cedarwood 3.0 g, ambrox 1.6 g, leather 0.8 g, papyrus 0.6 g.
Check: 2.0 + 4.0 + 12.0 + 82.0 = 100.0 g total.
Scent: creamy sandalwood like warm wood leads; powdery iris softens violet, dry papyrus and cedar keep it crisp, thin smoky leather underneath, cardamom flashes first. Ambrox warms the drydown.
1. Weigh base oils into a clean glass bottle, swirl.
2. Add heart oils, then top oil, swirling after each.
3. Pour in alcohol slowly, cap, shake gently 30 seconds.
4. Macerate 4 weeks in a cool dark cupboard; shake daily in week one, then weekly.
5. Coffee-filter into a spray bottle; rest 48 hours.
Patch test: one spray inside the elbow, wait 24 hours; stop if irritation. Keep away from flame and eyes; do not ingest.
"""

# Formula in grams: top, heart, base fragrance oils, then alcohol.
TOP_G = 2.0  # cardamom 2.0
HEART_G = 2.6 + 1.4  # iris + violet = 4.0
BASE_G = 6.0 + 3.0 + 1.6 + 0.8 + 0.6  # sandalwood, cedarwood, ambrox, leather, papyrus = 12.0
ALCOHOL_G = 82.0
TOTAL_G = TOP_G + HEART_G + BASE_G + ALCOHOL_G


def main():
    assert abs(TOTAL_G - 100.0) < 1e-9, TOTAL_G
    assert abs((TOP_G + HEART_G + BASE_G) - 18.0) < 1e-9  # 18% EDP dilution
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)

    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
