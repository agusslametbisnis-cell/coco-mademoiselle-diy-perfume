import os
ENTRY = "Sicilian Dawn — Coco Mademoiselle-inspired spray (30 ml, 15-min make)\nNeed: dark spray bottle, glass cup, dropper, funnel, 27 ml perfumer's alcohol (or high-proof grain alcohol), 3 drops glycerin, fragrance oils (60 drops ≈3 ml, ~10%).\nBuild backwards in cup so patchouli can't bully the flowers:\n1. Base: 8 patchouli, 2 vetiver, 6 vanilla, 9 white musk.\n2. Heart: 9 May rose, 7 jasmine, 3 lychee — my pink bridge from citrus to rose.\n3. Top: 10 Sicilian orange, 6 bergamot.\n4. Swirl 30 sec; stir in half the alcohol + glycerin; funnel into bottle, top up, shake 20 sec, label.\n5. Rest dark 24 h, shake twice. Patch-test first; keep from flame. Sniff a paper strip at 0/10/60 min: orange sparkle, rosy jasmine, then clean patchouli-vanilla musk. Dull? +2 bergamot. Harsh? +3 musk. Too sweet? +2 orange.\n"
out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
