#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes the complete upgraded instant-noodle recipe (one single pack) to
/output/entry.txt: exact amounts for the broth boost, protein, vegetables,
egg and toppings, timed cooking steps, two variations and three tips.
Deterministic: the same bytes on every run, no arguments, no network.
"""
import os
from pathlib import Path

RECIPE = """MISO-BUTTER NOODLES - 1 pack
Broth: 1 tbsp white miso, 15g butter, 1 tsp soy, 1 tsp rice vinegar, 1/2 tsp sugar, 1 tsp chilli crisp.
Protein: 1 egg, 60g sliced pork belly.
Veg: 60g spinach, 2 spring onions, 1 garlic clove.
Toppings: 1 tsp sesame seeds, 1 tsp sesame oil.
1. Boil 400ml water; cook egg 6 min, lift out, peel. Cook noodles in same water 2 min; drain, keep 60ml water.
2. Melt butter on medium; fry garlic 30 sec till golden; add pork, cook 2 min.
3. Stir in miso, soy, vinegar, sugar and the 60ml water; simmer 1 min.
4. Add noodles and spinach; toss 1 min till glossy. Top with halved egg, onions, seeds, oil, chilli crisp.
Variations: (1) Spicy lime: swap miso for 1 tbsp gochujang, finish with lime juice. (2) Veggie: swap pork for 80g mushrooms plus 100g cubed tofu.
Tips: (1) Noodles 2 min only - they finish in the sauce and stay springy. (2) The starchy 60ml water makes broth cling, not pool. (3) Salt the egg water, not the bowl, so the yolk stays rich and the broth balanced."""


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
