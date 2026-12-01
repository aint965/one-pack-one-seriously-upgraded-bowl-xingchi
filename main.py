"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe (one pack only) to
/output/entry.txt. No third-party dependencies, no network, deterministic.
"""

import os

RECIPE = """SMOKY MISO-BUTTER NOODLES

1 pack chicken instant noodles, 500 ml water.
Broth boost: 1 tsp white miso, 1 tbsp butter, 1/2 tsp smoked paprika, 1/4 tsp chilli flakes, 1 tsp sesame oil — smoky and rich, noodle-first.
Protein, veg: 80 g chicken breast, sliced thin; 40 g shredded carrot; 50 g baby spinach; 2 spring onions.
Egg: 1 large egg, 6 1/2 min.
Toppings: 1 tbsp crispy shallots, 1 tsp toasted sesame seeds, 1 lime wedge.
Method: 1) Boil egg 6 1/2 min; cool, peel, halve. 2) Boil 500 ml water on high; noodles 3 min. 3) Medium: stir in sachet, miso, butter, paprika, chilli flakes, sesame oil; chicken, carrot in, simmer 2 min. 4) Spinach, spring onions, 30 sec; heat off. 5) Bowl up; top with egg, shallots, sesame, lime.
Variations: (a) 80 g firm tofu for chicken, 1 tsp chilli crisp. (b) 1 tbsp rice vinegar for lime, 30 g sweetcorn.
Tips: 1) Same water — noodle starch thickens the broth. 2) Eat within 5 min or noodles go soggy. 3) Lime at the table — acid stays bright.
"""

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
