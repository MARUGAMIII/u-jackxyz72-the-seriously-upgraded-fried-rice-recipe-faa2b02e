#!/usr/bin/env python3
"""Golden Yolk Fried Rice -- make.fun entry.

Writes one complete fried rice recipe (1-1000 chars, pure ASCII) to
/output/entry.txt. The recipe's upgrade over plain soy-and-egg fried rice:
every grain of cold day-old rice is coated in egg yolk before it hits the
wok, so it fries golden and separate, and the rice is pressed flat and left
alone so the base crackles into a smoky, socarrat-like crust. Sauce is
poured round the wok edge, never on top, so it caramelises instead of
soaking the grains.
"""

import os

ENTRY = """GOLDEN YOLK FRIED RICE
SAUCE: 1 tbsp soy, 1 tsp fish sauce, 1 tsp oyster sauce, 1/2 tsp sugar, 1 tsp chili crisp, 1 tsp sesame oil.
NEED: 3 cups cold day-old rice, 2 eggs, yolks/whites split, 2 lap cheong or 150g shrimp, 1/2 cup peas, 3 garlic cloves, 1 tsp ginger, 2 spring onions.
1. Toss rice with yolks till gold: the yolk coat keeps grains separate.
2. Wok, max heat, 1 tbsp oil till smoking. Fry sausage 2 min till crisp; add garlic, ginger, onion whites, 30 sec.
3. Add rice, spread flat, press down, leave 60 sec for a crackling smoky base, toss, repeat.
4. Push rice aside, scramble whites 30 sec, fold in. Pour sauce round the wok edge so it sizzles, toss 1 min. Add peas, toss 30 sec, top with greens.
VARY: Kimchi - swap sausage for 1/2 cup kimchi + 1 tbsp its juice, no fish sauce. Breakfast - top with a fried egg, chili crisp.
TIPS: Cold day-old rice; warm rice steams and clumps. Never crowd the wok; it steams, never smokes. Sauce round the edge, never on top, so it caramelises."""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"Wrote {path}: {len(text)} chars, "
          f"{len(text.encode('utf-8'))} bytes, "
          f"ascii={all(ord(c) < 128 for c in text)}")


if __name__ == "__main__":
    main()
