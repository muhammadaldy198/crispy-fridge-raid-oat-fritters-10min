from pathlib import Path

# Crisp edges plus a cool dip carry the whole plate.

RECIPE = """Crispy Fridge-Raid Oat Fritters
10 minutes, 1 serving, one pan, tired-student easy. About 40g protein.
Ingredients: 2 eggs; 60g rolled oats; 170g Greek yogurt, divided; 80g frozen peas; 2 spring onions, sliced; 1 tsp oil; 1/2 tsp smoked paprika; 1/4 tsp garlic powder; 1/4 tsp salt; 2 tbsp water.
1. Whisk eggs, 70g yogurt, water, paprika, garlic powder and salt for 30 seconds. Stir in oats, peas and spring onions; rest 2 minutes to thicken.
2. Heat oil in a non-stick pan on medium-high for 1 minute. Spoon in 4 mounds and flatten to 1cm thick.
3. Fry 3 minutes until deep-golden and crisp at the edges. Flip and fry 2 minutes more, until set but still tender inside.
4. Rest 1 minute. Serve with remaining 100g yogurt for a cool, tangy dip against the hot, crunchy fritters and sweet popping peas.
Cheap, filling and washing-up-light: crisp outside, soft centre, no fancy shopping needed. Frozen peas go in straight from the freezer, so there is no thawing or extra bowl.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
