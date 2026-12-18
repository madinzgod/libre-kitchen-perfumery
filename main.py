import os

ENTRY = """Libre-inspired perfume, original blend, one 30g bottle
Top: lavender oil 1.0g, mandarin oil 0.6g, blackcurrant accord 0.3g, petitgrain oil 0.2g
Heart: orange blossom absolute 1.1g, jasmine absolute 0.3g, lavender absolute 0.6g
Base: musk accord 0.6g, vanilla absolute 0.7g, cedar oil 0.4g, ambergris accord 0.2g
Concentrate 6g + perfumer's alcohol 24g = 30g (20%).
1) Glass on 0.01g scale, tare. Add base, heart, top, taring between each. Overshot? Note it, never scoop out; alcohol = 4x concentrate.
2) Stir 1 min, add alcohol slowly, stir, funnel into bottle, label date.
3) Macerate dark 14 days, shake every 2-3 days, rest 2 days: lavender-mandarin, then orange blossom, then vanilla-musk.
Safety: patch-test inside elbow 24h; stop if itchy/red. Avoid eyes, broken skin, flame."""

assert 1 <= len(ENTRY) <= 800, len(ENTRY)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
