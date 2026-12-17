import os

TEXT = """Perfect Iced Matcha Latte
Use 4g ceremonial matcha, 60g water, 180g cold whole milk, 12g honey and 100g ice.
1. Sift matcha into a bowl. Whisk in 15g water to a smooth paste, add the other 45g, then whisk in quick M strokes for 20 seconds until lightly frothy.
2. Stir honey into milk in a tall glass, add ice, and pour matcha slowly over a spoon's back to layer it. Stir before sipping.
Tip: Keep the water at 75°C—hotter water makes matcha bitter.
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
