"""Donut Duel entry: writes a complete, beginner-proof donut recipe to entry.txt.

Deterministic, stdlib only. The recipe is a fixed string: same bytes on every run.
"""

import os

RECIPE = """Brown-Butter Maple Ring Donuts (makes 12)

Dough: 500g plain flour, 60g caster sugar, 7g instant yeast, 1 tsp fine salt, 240ml warm whole milk (40°C), 2 large eggs, 60g soft unsalted butter, 1 tsp vanilla extract.
1. Whisk flour, sugar, yeast and salt in a large bowl. Add milk, eggs and vanilla; mix to a shaggy dough. Knead in the butter, 8 min, until smooth and elastic.
2. Cover and rise 60 min in a warm spot until doubled in size.
3. Roll dough 1.5cm thick. Flour the cutter and cut 12 rings (8cm cutter, 3cm hole); re-roll scraps once only. Rest 30 min until puffy.
4. Heat oil to 175°C and hold it there: too cool and donuts soak up oil, too hot and they brown raw inside. Fry 3 at a time, 60-75 sec per side, until deep golden. Drain 2 min on a wire rack.
Glaze: melt 40g butter until nutty brown, then whisk with 120g icing sugar, 3 tbsp maple syrup, 2 tbsp milk and a pinch of salt. Dip the warm donuts and scatter over 30g chopped toasted pecans. Best eaten within 4 hours."""


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
