#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest — writes one toast recipe to entry.txt.

The recipe: Midnight Milo Cloud Toast. One slice of bread, four pantry
things (butter, Milo, condensed milk, salt), two minutes. The twist is
the pinch of salt: salt makes chocolate taste more like itself, so the
Milo turns from merely sweet to deep and almost fudgy. The whole thing
is built to be mouthwatering (butter melting into hot toast, a
chocolate-malt snowdrift, a slow zigzag of condensed milk), clever
(the salt trick), and genuinely easy (toast, spread, dust, drizzle,
pinch — no skill, no extra equipment).
"""

import os

RECIPE = (
    "Midnight Milo Cloud Toast\n"
    "\n"
    "Toast one thick slice of white bread until the edges turn crisp and golden. "
    "While it's still hot, spread butter over it so it melts straight into the crumb. "
    "Dust the whole slice generously with Milo (chocolate malt powder) — be generous, "
    "you want a proper snowdrift. Drizzle condensed milk in a slow zigzag over the top. "
    "Finish with the tiniest pinch of salt.\n"
    "\n"
    "That pinch is the whole trick: salt makes chocolate taste more like itself, "
    "so the Milo turns from merely sweet to deep and almost fudgy. Two minutes, "
    "four pantry things, and it tastes like the kitchen stayed up late just for you."
)

# Validate the recipe: non-empty UTF-8 text, short (a "short toast recipe").
if not RECIPE.strip():
    raise SystemExit("RECIPE must not be only whitespace.")
if not 1 <= len(RECIPE) <= 2000:
    raise SystemExit(f"RECIPE must be 1-2000 characters, got {len(RECIPE)}.")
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
