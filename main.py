"""Vanilla coffee room scent entry.

Kitchen ingredients only, exact quantities, room scent only:
no skin application, no flammable solvents, gentle simmer.
"""

import os

TEXT = """Vanilla-Coffee Room Scent (one small saucepan)
Ingredients: 500 g water, 20 g ground coffee, 5 g vanilla extract or 1 split vanilla pod, 10 g brown sugar, 1 cinnamon stick, 2 strips of orange peel.
Steps:
1. Add everything to a saucepan and bring just to a simmer — never a rolling boil.
2. Turn to the lowest heat for 20-30 minutes, topping up with 100 g water if it drops.
3. Let it cool, strain into a jar, and re-simmer the next day; it keeps 3 days in the fridge.
Scent: warm café vanilla over soft spice and orange, like standing in a bakery doorway. Room scent only — do not apply to skin."""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
