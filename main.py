"""Write the same-face AI image formula to /output/entry.txt."""

import os

FORMULA = (
    "Mira Vale, 28, invented. FACE LOCK (never edit): oval face, "
    "soft-square jaw; wide-set almond hazel eyes, one eye-width apart; "
    "straight low brows; narrow nose, round tip; full lower lip, left "
    "corner up; olive skin, pores, nose freckles; black centre-part, low "
    "hairline, silver left-temple streak.\n"
    "STYLE LOCK: photo 35mm editorial, muted teal-amber, fine grain, "
    "matte skin, no beauty filter.\n"
    "LIGHT LOCK: warm 3200K key left 45deg, teal rim right, soft shadow, "
    "low contrast.\n"
    "TEMPLATE: [FACE]+[STYLE]+[LIGHT] {pose=standing, eyes to lens} "
    "{wardrobe=charcoal blazer} {camera=85mm f/2.8 waist-up} "
    "{scene=studio}; same seed/face-ref; neg: new face, plastic skin, "
    "extra fingers.\n"
    "SCENES (locks fixed): 1 rainy Tokyo alley, umbrella, neon. 2 Lisbon "
    "cafe, linen shirt, coffee. 3 snowy cabin porch, red parka, lantern.\n"
    "CHECK pass/fail: eyes/brows/nose/mouth/hairline/streak match; 5 "
    "unfused fingers/hand; key left-warm, rim right-teal; no palette "
    "creep; pores/grain, no waxy noise. Fail: redo, slot only."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
