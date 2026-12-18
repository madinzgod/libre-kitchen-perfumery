import os

ENTRY = """Libre-inspired perfume, original blend, one 50g bottle. Scent oils/accords (accord = ready blend), grams:
Top: lavender 1.7g, mandarin 1.0g, blackcurrant 0.5g, petitgrain 0.3g
Heart: orange blossom 1.8g, jasmine 0.5g, lavender 1.0g
Base: musk 1.0g, vanilla 1.2g, cedar 0.7g, ambergris 0.3g
Scent total 10.0g + perfumer's alcohol 40.0g = 50g (20%).
1) Glass on 0.01g scale, press tare. Add base, heart, top; tare and tick off each. Overshot? Note real amount, never scoop out.
2) Stir 1 min, add alcohol slowly, stir, funnel into spray bottle, label name+date.
3) Macerate dark 14 days, shake every 2-3 days, rest 2 days. Test on paper: citrus-lavender, orange blossom-jasmine, vanilla-musk-cedar.
Safety: patch-test inside elbow 24h; stop if itchy/red. Avoid eyes, broken skin, flame."""

assert 1 <= len(ENTRY) <= 800, len(ENTRY)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
