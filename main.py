#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula - round 2 entry.

The brief asks for one short cold brew concentrate recipe for a home
brewer with a kitchen scale, a jar, a filter and basic tools: exact
grams of coffee and water, a grind cue, a steep time, a dilution ratio
and one pro secret that keeps the cup free of bitterness, in plain
English, within a 180 character cap. A specialty-roaster judge compares
recipes on ratio precision, repeatability, flavor balance and
crystal-clear steps.

Round 1 feedback (parent summary): exact numbers worked, but the recipe
read like a standard recipe. Round 2 keeps the proven 100g:500g (1:5),
sea-salt grind, 16h steep, paper-filter / never squeeze and 1:2 dilution,
and adds one distinctive barista move with a failure it prevents.

Three original variants drafted this session:

A (chosen) - the 60-second bloom:
  "100g sea-salt-coarse coffee+500g cold water (1:5). Bloom 60s/100g,
   top up, one stir: no dry spots. Chill 16h, paper-filter, never
   squeeze. Dilute 1:2; pinch salt, no bitterness." (177 chars)
  Wetting the grounds first kills the dry spots that steep unevenly
  and turn bitter-sour; one stir only, so fines stay settled. Naming
  the failure it prevents ("no dry spots") is the payoff a plain
  recipe lacks. A first wording ran 188 chars and failed the cap
  check in testing; tightened verbs (top up, one stir, chill) brought
  it to 177 without dropping any required element.

B (rejected) - sink the crust at hour 12:
  "100g sea-salt-coarse coffee + 500g cold water (1:5) in a jar; stir,
   fridge 16h, sink the crust once at hour 12. Paper-filter, never
   squeeze. Dilute 1:2; pinch salt for a sweet finish."
  Rejected: a mid-steep wake-up call hurts repeatability and breaks
  the 3-minute, set-and-forget promise.

C (rejected) - double filter and rest:
  "100g sea-salt-coarse coffee + 500g cold water (1:5); stir 10s,
   fridge 16h. Paper-filter twice, never squeeze, rest 10 min.
   Dilute 1:2 over ice; pinch salt keeps it smooth, never bitter."
  Rejected: extra filtering and resting is generic polish, adds work,
  and spends characters without a memorable secret.
"""

import os
import sys

# The recipe the program writes. Every required element is in it:
# exact grams (100g coffee, 500g water, 1:5), grind cue
# (sea-salt-coarse), steep time (fridge 16h), dilution (1:2), and the
# pro secret (60s bloom + one stir + pinch of salt, never squeeze).
RECIPE = (
    "100g sea-salt-coarse coffee+500g cold water (1:5). "
    "Bloom 60s/100g, top up, one stir: no dry spots. "
    "Chill 16h, paper-filter, never squeeze. "
    "Dilute 1:2; pinch salt, no bitterness."
)

MAX_CHARS = 180


def check(recipe):
    """Fail loudly if the recipe ever breaks the brief's hard rules."""
    assert len(recipe) <= MAX_CHARS, f"over cap: {len(recipe)} chars"
    for needed in ("100g", "500g", "1:5", "16h", "1:2"):
        assert needed in recipe, f"missing required element: {needed}"
    assert recipe.isascii(), "plain English only"
    return recipe


def main():
    recipe = check(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(recipe + "\n")
        os.chmod(path, 0o644)
    except OSError:
        # Local runs without a writable output dir still print the entry.
        pass
    print(recipe)
    return 0


if __name__ == "__main__":
    sys.exit(main())
