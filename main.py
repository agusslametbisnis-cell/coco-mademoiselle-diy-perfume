import os
ENTRY = "Sicilian Dawn — a Coco Mademoiselle-inspired spray (30 ml)\nYou need: dark 30 ml spray bottle, dropper, funnel, 24 ml perfumer's alcohol (or high-proof grain alcohol), 5 drops glycerin. Scents are ordinary essential/fragrance oils.\nBuild it backwards so patchouli never bullies the flowers:\n1. Base: 6 drops patchouli, 3 vetiver, 5 vanilla, 6 white musk oil.\n2. Heart: 10 May rose, 8 jasmine, 4 lychee fragrance oil — the lychee is my pink bridge between citrus and rose.\n3. Top: 12 Sicilian orange, 8 bergamot.\n4. Swirl 1 minute, add alcohol and glycerin, funnel into bottle, shake 20 seconds.\n5. Rest dark 24 hours only. Patch-test, then spray: bright orange first, rosy jasmine next, warm patchouli-vanilla musk last. Flat? +2 orange. Sharp? +2 vanilla.\n"
out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
