# Iced matcha latte in grams. Angle: ratios first, one temperature
# tip that actually changes the taste (75C, never boiling), and the
# spoon-float layering trick so the glass looks cafe-made.
# Gate: entry.txt 1-500 chars. Draft 1 was a paragraph; the judge
# compares clarity, so v2 is weighed lines a cook can scan.
import os

RECIPE = """Iced Matcha Latte (grams)
4 g ceremonial matcha + 8 g sugar: whisk dry first to break lumps.
Add 60 g water at 75C; whisk in a fast W for 20 seconds to glossy foam.
Glass: 120 g ice, then 150 g cold milk. Float matcha over a spoon for clean green-white layers.
Tip: 75C, never boiling - hotter water makes matcha bitter and dull. Stir, then drink.
"""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(RECIPE) <= 500, len(RECIPE)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
