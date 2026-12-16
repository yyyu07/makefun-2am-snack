import os

RECIPE = """Midnight Cheese-Skirt Egg Tortilla

Ingredients:
- 1 flour tortilla
- 1 egg, beaten with a pinch of salt
- A handful of shredded cheese

Steps:
1. Pour egg into a hot nonstick pan and immediately lay tortilla on top.
2. When egg sets, flip; scatter cheese over half, letting some spill onto pan.
3. Fold tortilla over cheese. Press and cook until outside crisps and spilled cheese turns lacy and golden.
4. Rest one minute, then tear—not cut—into wedges so the crisp cheese skirt shatters over each bite.
"""

word_count = len(RECIPE.split())
assert word_count <= 120, f"Recipe is {word_count} words; limit is 120"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)

print(RECIPE)
print(f"Word count: {word_count}")
