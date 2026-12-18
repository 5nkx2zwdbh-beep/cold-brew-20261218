#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula.

The whole recipe has to fit inside 180 characters and still carry
exact grams, a grind cue, a steep time, a dilution ratio and one
pro secret against bitterness. Ratio chosen: 60 g coffee to 500 g
water, a strong concentrate that dilutes 1:1. The secret is the
pair home brewers skip: a pinch of salt, and never squeezing the
grounds when filtering, because squeezing pushes bitter fines
through. Hand-written 2026-12-18; length verified locally.
Twelve hours in the fridge is the repeatable home timing.
"""
import os
from pathlib import Path

RECIPE = ("60g coarse-ground coffee + 500g cold water in a jar, stir, "
          "fridge 12h, filter gently; dilute 1:1 with cold water. "
          "Secret: pinch of salt, never squeeze the grounds.")


def verify(recipe):
    assert len(recipe) <= 180, len(recipe)
    for needed in ("60g", "500g", "coarse", "12h", "1:1", "salt"):
        assert needed in recipe, needed
    return recipe


def main():
    text = verify(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
