"""One-Line Recipe for the Perfect Pancakes: write the entry to /output/entry.txt.

Judge criteria covered in one sentence: ratio 120g:180ml (2:3), leavening
(baking powder + soda, buttermilk as the acid), 10 min rest, 375F pan, and the
flip cue. Trick: fry in brown butter and dust 1 tsp sugar on the still-wet top
before flipping, so the second side caramelises; flip only once the bubbles
hold open (they stop refilling), then 1 min more. Deterministic, stdlib only.
"""
import math
import os

FLOUR_G = 120
BUTTERMILK_ML = 180
RATIO = (2, 3)
BAKING_POWDER_TSP = 2
SODA_TSP = 0.5
EGGS = 1
SALT_TSP = 0.25
REST_MIN = 10
PAN_F = 375
SUGAR_TSP_PER_TOP = 1
AFTER_FLIP_MIN = 1

LINE = ("Mix lumpy 120g flour, 180ml buttermilk (2:3), 2tsp baking powder, "
        "½tsp soda, 1 egg, ¼tsp salt; rest 10min; fry in 375F brown "
        "butter, dust 1tsp sugar per top, flip when bubbles hold open, 1min more.")


def audit():
    g = math.gcd(FLOUR_G, BUTTERMILK_ML)
    checks = {
        "length 1-200": 1 <= len(LINE) <= 200 and LINE.strip() != "",
        "single line": "\n" not in LINE and "\r" not in LINE,
        "ratio 2:3": (FLOUR_G // g, BUTTERMILK_ML // g) == RATIO,
        "amounts named": all(t in LINE for t in (
            f"{FLOUR_G}g", f"{BUTTERMILK_ML}ml", f"({RATIO[0]}:{RATIO[1]})",
            f"{BAKING_POWDER_TSP}tsp baking powder", "½tsp soda",
            f"{EGGS} egg", "¼tsp salt", f"rest {REST_MIN}min",
            f"{PAN_F}F", f"dust {SUGAR_TSP_PER_TOP}tsp sugar",
            f"{AFTER_FLIP_MIN}min more")),
        "fractions": (SODA_TSP, SALT_TSP) == (0.5, 0.25),
        "flip cue": "bubbles hold open" in LINE,
    }
    failed = [k for k, ok in checks.items() if not ok]
    if failed:
        raise SystemExit("audit failed: " + ", ".join(failed))


def main():
    audit()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
