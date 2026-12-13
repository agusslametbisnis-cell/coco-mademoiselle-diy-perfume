import os

# Sicilian Dawn: a Coco Mademoiselle-inspired DIY spray, built backwards
# (base first) so the patchouli cannot bully the flowers.
LINES = [
    "Sicilian Dawn — Coco Mademoiselle-inspired spray (30 ml, 15-min make)",
    "Need: dark spray bottle, glass cup, dropper, funnel, 27 ml perfumer's alcohol (or grain alcohol), 3 drops glycerin, fragrance oils (60 drops ≈3 ml, ~10%).",
    "Build backwards so patchouli can't bully the flowers:",
    "1. Base: 8 patchouli, 2 vetiver, 6 vanilla, 9 white musk.",
    "2. Heart: 9 May rose, 7 jasmine, 3 lychee — my pink bridge from citrus to rose.",
    "3. Top: 10 Sicilian orange, 6 bergamot.",
    "4. Swirl 30 sec; stir in half the alcohol + glycerin; funnel into bottle, top up, shake 20 sec, label date.",
    "5. Rest dark 24 h, shake twice. Patch-test; keep from flame. Sniff a paper strip at 0/10/60 min: orange sparkle, rosy jasmine, clean patchouli-vanilla musk. Dull? +2 bergamot. Harsh? +3 musk. Too sweet? +2 orange.",
]
ENTRY = "\n".join(LINES) + "\n"

out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
