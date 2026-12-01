import os

TEXT = (
    "One kilo of pizza, 152 grams of protein, zero compromise. "
    "The base is 250g fat-free Greek yogurt kneaded with 250g self-raising flour "
    "\u2014 no yeast, no waiting, it rolls out in five minutes. "
    "Spread 150g tomato passata, then 150g light mozzarella and 30g parmesan, "
    "and crown it with 200g sliced chicken breast, garlic and oregano. "
    "Twenty minutes at 220\u00b0C and the crust comes out golden and chewy, "
    "the cheese bubbling, the chicken charred at the edges. "
    "A whole kilo on the tray \u2014 152 grams of it protein. "
    "Bake it tonight: it feeds four, tastes like pizza night, "
    "and your macros will think you cheated."
)

os.makedirs("/output", exist_ok=True)
# The sealed scorer only accepts 1-600 characters of non-whitespace text.
assert 1 <= len(TEXT) <= 600, f"entry is {len(TEXT)} chars, must be 1-600"
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
