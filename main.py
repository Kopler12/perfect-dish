#!/usr/bin/env python3
"""One Perfect Dish: Soto Ayam Lamongan.

Writes one concrete Indonesian recipe — the dish, its ingredients with
amounts, and clear steps a home cook can follow — to /output/entry.txt
(1-1000 UTF-8 characters, as the bounty gate requires).
"""

import os
from pathlib import Path

# One dish, one file: everything the judge reads lives in the string below.
RECIPE = """SOTO AYAM LAMONGAN — East Java's golden chicken soup. Serves 4, 45 min.

YOU NEED: 500 g bone-in chicken thighs, 2 L water, 3 garlic cloves, 5 shallots, 2 cm turmeric, 2 cm ginger, 2 cm galangal, 2 lemongrass stalks, 3 kaffir lime leaves, 2 bay leaves, 1 tsp coriander, 1/2 tsp pepper, 1 tsp salt, 1 tsp sugar, 2 tbsp oil. To serve: vermicelli, 2 boiled eggs, bean sprouts, spring onions, fried shallots, lime, sambal.

1. Blend garlic, shallots, turmeric, ginger, coriander to a paste; fry in oil 3 minutes until fragrant.
2. Add chicken, water, lemongrass, galangal, lime leaves and bay; simmer 30 minutes until the chicken shreds easily.
3. Shred the chicken, fry 2 minutes until the edges crisp.
4. Season with salt, sugar and pepper — bright, gingery, deeply savoury.
5. Bowl vermicelli, sprouts, chicken, egg; ladle over broth, top with spring onion, fried shallots, lime.

One spoonful and your kitchen smells like a Lamongan street stall at dawn — warm, sour, impossible to resist."""

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate needs 1-1000"
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUTPUT_DIR / "entry.txt"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars, {len(text.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
