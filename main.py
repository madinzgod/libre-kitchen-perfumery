import os

ENTRY = """Libre Kitchen Perfume (30 g)
Original inspired-by—lavender–orange blossom core; mandarin/blackcurrant sparkle; vanilla–musk–cedar drydown.
Grams: 6.00 concentrate + 24.00 perfumer alcohol = 30.00 (20%).
Top: lavender oil .90, mandarin oil .60, blackcurrant acc. .30, petitgrain oil .20.
Heart: orange blossom abs. 1.00, jasmine abs. .60, lavender abs. .50.
Base: musk acc. .70, vanilla abs. .60, cedar oil .40, ambergris acc. .20.
2.00+2.10+1.90=6.00. Tare beaker, 0.01 g scale; weigh base→heart→top dropwise at target. Overshoot? Note it, don't scoop; alcohol=concentrate×4 (20%).
Stir 1 min, add alcohol slowly, spray bottle, label date. Macerate 14 d cool/dark, shake each 2–3 d, rest 2 d; judge on skin day 16+.
Safety—patch-test elbow 24 h; stop if irritated. Avoid eyes/broken skin/flame."""

assert 1 <= len(ENTRY) <= 800, len(ENTRY)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
