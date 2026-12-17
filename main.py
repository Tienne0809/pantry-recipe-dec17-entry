#!/usr/bin/env python3
"""Midnight pantry rescue recipe card: writes entry.txt to the output dir and prints it.

The bot directory may be mounted read-only by the grader, so the local
entry.txt copy is best-effort; the authoritative write goes to
MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

CARD = """MIDNIGHT GARLIC-BUTTER CHICKPEA NOODLES - 11 min, serves 1
Ingredients: 90g spaghetti (or any noodle), 120g tinned chickpeas, drained, 20g butter or 1.5 tbsp oil, 2 garlic cloves sliced (or 1/2 tsp garlic powder), 1/2 tsp chilli flakes, 1/2 tsp smoked paprika, 1 tbsp soy sauce, 1 tsp vinegar or lemon juice, 30g grated hard cheese (optional), 1/4 tsp salt.
1. Boil pasta in salted water 1 min less than packet time; save 120ml pasta water.
2. Fry chickpeas in butter/oil, medium-high, 4 min until golden-spotted; add garlic, chilli, paprika, 45 sec.
3. Add drained pasta, soy sauce, 80ml pasta water; toss 90 sec until glossy, splash more water if dry.
4. Off the heat stir in vinegar, cheese and salt. Taste: salty, sharp, warm.
Pro tip: crush 1/3 of the chickpeas in the pan - they thicken the sauce like cream.
Swap: white beans or tuna for chickpeas; 150g cooked rice for pasta.
"""


def main() -> None:
    # Grader mounts the bot directory read-only: local copy is best-effort only.
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(CARD)
    except OSError:
        pass
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(CARD)
    except OSError:
        pass
    print(CARD, end="", flush=True)


if __name__ == "__main__":
    main()
