# Draft notes: gate is one line of 1-200 characters, one sentence, and
# the judge weighs completeness first: broth, noodles, tare/seasoning,
# toppings, plus one memorable trick, then cookability tonight.
# - Broth built, not just named: 500ml chicken stock simmered 15 min
#   with ginger, garlic and shiitake gives a real base in weeknight
#   time, no twelve-hour tonkotsu fantasy nobody can cook tonight.
# - Tare in numbers: 2 tbsp soy and 1 tbsp miso is the seasoning a
#   cook can measure, and sesame oil carries the aroma on top.
# - Fresh ramen at 90 seconds is the timing detail the brief asks
#   for; dried noodles would need longer and blur the bite.
# - Toppings stay classic and quick: spring onion, nori and chilli
#   crisp need no extra pan, so the one line stays honest.
# - The trick: whisking an egg yolk in off the heat, carbonara-style,
#   turns a thin stock silky without cream, butter or a long boil.
# - That yolk also replaces the usual jammy egg, saving characters
#   while keeping egg richness in every spoonful of broth.
# - Cut: chashu, corn, beansprouts and lime. Each cost characters
#   the line needs for quantities, timing and the yolk trick.
# - Semicolons keep it one sentence while reading like steps a cook
#   follows in order: simmer, season, noodles, toppings, finish.

import os

ENTRY = (
    "Simmer 500ml chicken stock, ginger, garlic, shiitake 15 min; "
    "add 2 tbsp soy, 1 tbsp miso, sesame oil; cook fresh ramen "
    "90s; top spring onion, nori, chilli crisp; whisk egg yolk "
    "off heat till silky."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
