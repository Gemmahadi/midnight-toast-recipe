#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest — writes one toast recipe to entry.txt.

The recipe: Midnight Milo Cloud Toast. One slice of bread, four pantry
things (butter, Milo, condensed milk, salt), two minutes. The twist is
the pinch of salt: salt wakes the chocolate up, so the Milo turns from
merely sweet to deep and almost fudgy. Built to be mouthwatering
(butter melting into hot toast, a chocolate-malt snowdrift, a slow
zigzag of condensed milk, eaten warm while the butter is still glossy),
clever (the salt trick), and genuinely easy (toast, spread, dust,
drizzle, pinch — no skill, no extra equipment).
"""

import os

RECIPE = (
    "Midnight Milo Cloud Toast\n"
    "\n"
    "Toast one thick slice of white bread until the edges are crisp and golden. "
    "While it is still steaming, spread 1 tbsp butter over it so it sinks into "
    "the crumb. Shower on 2 tsp Milo in a thick chocolate-malt snowdrift. Zigzag "
    "1 tsp condensed milk over the top, then finish with one tiny pinch of salt.\n"
    "\n"
    "That pinch is the whole trick: salt wakes the chocolate up, so the Milo turns "
    "from merely sweet to deep and almost fudgy. Eat it warm, while the butter is "
    "still glossy. Two minutes, no skill — a midnight cloud that tastes like the "
    "kitchen stayed up late for you."
)

# Validate the recipe: non-empty UTF-8 text, 1-600 characters (gate).
if not RECIPE.strip():
    raise SystemExit("RECIPE must not be only whitespace.")
if not 1 <= len(RECIPE) <= 600:
    raise SystemExit(f"RECIPE must be 1-600 characters, got {len(RECIPE)}.")
RECIPE.encode("utf-8")


def _output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw is not None and raw.strip() == "":
        raw = None
    return raw or "./output"


def main():
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    print(f"wrote {path}: {len(RECIPE)} chars")


if __name__ == "__main__":
    main()
