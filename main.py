import os

ENTRY = """Libre-Inspired Kitchen Perfume (30 g)
Original inspired-by, not proprietary. 6.00 g concentrate (20%) + 24.00 g perfumer's alcohol = 30.00 g spray.
Top: lavender oil 0.90 g, mandarin oil 0.60 g, blackcurrant accord 0.30 g, petitgrain oil 0.20 g.
Heart: orange blossom absolute 1.00 g, jasmine absolute 0.60 g, lavender absolute 0.50 g.
Base: musk accord 0.70 g, vanilla absolute 0.60 g, cedar oil 0.40 g, ambergris accord 0.20 g.
Check: 2.00+2.10+1.90=6.00 g. Tare a beaker on a 0.01 g scale; add base, heart, then top dropwise (pipette). Stir 1 min, add alcohol slowly, stir, dark spray bottle. Label start date; macerate 14 days cool/dark, shake every 2-3 days, rest 2 days.
Safety: patch-test inner elbow 24 h; stop if irritated. Avoid eyes/broken skin and flame."""

assert 1 <= len(ENTRY) <= 800, len(ENTRY)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
