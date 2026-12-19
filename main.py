import os

ENTRY = """Libre-inspired perfume, original blend, one 50g bottle. Oils/accords (ready blends), grams:
Top: lavender 1.7, mandarin 1.0, blackcurrant 0.5, petitgrain 0.3
Heart: orange blossom 1.8, jasmine 0.5, lavender 1.0
Base: musk 1.0, vanilla 1.2, cedar 0.7, ambergris 0.3
Scent total 10g + perfumer's alcohol 40g = 50g (20%). No scale? 1g oil ≈ 25 drops.
1) Glass on 0.01g scale, tare. Add base, heart, top; tick each. Overshot? Note it, never scoop out.
2) Stir 1 min, add alcohol slowly, funnel to bottle, label name+date.
3) Macerate dark 14 days, shake every 2-3 days, rest 2 days.
Paper test: citrus-lavender → orange blossom-jasmine → vanilla-musk-cedar. Too sweet +0.3g cedar; too sharp +0.3g vanilla, re-rest 3 days.
Safety: patch-test elbow 24h, stop if itchy/red. Avoid eyes, broken skin, flame."""

assert 1 <= len(ENTRY) <= 800, len(ENTRY)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
