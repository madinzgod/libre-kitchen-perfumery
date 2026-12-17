import os

ENTRY = """Inspired-by Libre, 30 g (original)
Hero: lavender 1.60 g > orange blossom 1.10 g.
Top: lavender oil 1.00 g, mandarin oil 0.60 g, blackcurrant acc. 0.30 g, petitgrain oil 0.20 g
Heart: orange blossom abs. 1.10 g, jasmine abs. 0.30 g, lavender abs. 0.60 g
Base: musk acc. 0.60 g, vanilla abs. 0.70 g, cedar oil 0.40 g, ambergris acc. 0.20 g
2.10+2.00+1.90=6.00 g; +24.00 g perfumer alcohol=30.00 g (20%).
1) Tare, 0.01 g scale; weigh base>heart>top. Overshoot: note, no scoop; alcohol=4x concentrate.
2) Stir 1 min; add alcohol slowly.
3) Bottle+label date.
4) Macerate 14 d dark, shake every 2-3 d; rest 2 d; judge day 16+.
Use: spray pulse points; store dark.
Safety: patch-test elbow 24 h; stop if irritated; avoid eyes/broken skin/flame."""

assert 1 <= len(ENTRY) <= 800, len(ENTRY)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
