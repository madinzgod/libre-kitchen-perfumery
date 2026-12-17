import os

ENTRY = """Original inspired-by Libre, 30g; lavender-led
Top: lavender oil 1.0g, mandarin oil 0.6g, blackcurrant acc. 0.3g, petitgrain oil 0.2g
Heart: orange blossom abs. 1.1g, jasmine abs. 0.3g, lavender abs. 0.6g
Base: musk acc. 0.6g, vanilla abs. 0.7g, cedar oil 0.4g, ambergris acc. 0.2g
2.1+2+1.9=6g; +24g perfumer alcohol=30g (20%).
Check: open lavender-mandarin, heart orange blossom, dry vanilla-musk.
1) Tare, 0.01g scale, base>heart>top; overshoot: note, no scoop, alcohol=4x concentrate.
2) Stir 1min; add alcohol slowly, bottle+label date.
3) Macerate 14d dark, shake 2-3d; rest 2d; judge d16+. Spray pulse; store dark.
Safety: patch-test elbow 24h; stop if irritated; avoid eyes/broken skin/flame."""

assert 1 <= len(ENTRY) <= 800, len(ENTRY)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
