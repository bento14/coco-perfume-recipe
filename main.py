"""Coco Mademoiselle-inspired DIY perfume recipe (make.fun entry).

Writes one short beginner recipe to /output/entry.txt, built from the
public notes: Sicilian orange and bergamot on top; May rose, jasmine
and lychee in the heart; patchouli, vetiver, vanilla and white musk
at the base. 60 drops (about 3 ml) of ordinary essential/fragrance
oils in 27 ml perfumer's alcohol makes a 30 ml, 10% spray in one
afternoon, with no lab gear and no long maceration. The fresh idea:
half the citrus goes in last, next day, so the opening stays bright.
"""

import os
from pathlib import Path

ENTRY = """MADEMOISELLE AT HOME — 30 ml spray (10%), one afternoon
You need: 30 ml glass spray bottle, dropper, perfumer's alcohol (or 190-proof vodka), and these craft/pharmacy oils.
1) BASE first: vanilla oil 9 drops, white musk fragrance oil 9, patchouli 7, vetiver 3.
2) HEART: May rose 7, jasmine 7, lychee fragrance oil 4 — lychee bridges citrus to flowers.
3) TOP, half now: Sicilian orange 4, bergamot (FCF) 3. Swirl 10 seconds.
4) Add 27 ml alcohol (60 drops ≈ 3 ml + 27 = 30 ml). Cap, shake gently, rest overnight in a dark cupboard — no long maceration.
5) Next day add the other citrus half (orange 4, bergamot 3), shake, wear 2 sprays on wrists/neck: bright citrus, rose-jasmine heart, warm patchouli-vanilla-musk dry-down.
Patch-test first; FCF bergamot for sun; keep from flames."""

assert 1 <= len(ENTRY) <= 800, f"entry must be 1-800 chars, got {len(ENTRY)}"

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
print(f"wrote {len(ENTRY)} characters to {out}")
