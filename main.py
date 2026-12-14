"""Coco Mademoiselle-inspired DIY perfume recipe, v2 (make.fun entry).

Writes one short beginner recipe to /output/entry.txt, built from the
public notes: Sicilian orange and bergamot on top; May rose, jasmine
and lychee in the heart; patchouli, vetiver, vanilla and white musk
at the base. V2 drops v1's alcohol spray and next-day citrus split:
a 10 ml rollerball in fractionated coconut oil, 20 drops total,
ready to wear in 10 minutes with no maceration, plus fix-it drops
so a beginner can tune the result instead of starting over.
"""

import os
from pathlib import Path

ENTRY = """MADEMOISELLE ROLLER - 10 ml, ready in 10 minutes
No alcohol, no waiting: a pocket rollerball in the spirit of Coco Mademoiselle.
You need: 10 ml roller bottle, fractionated coconut (or jojoba) oil, and craft-store cosmetic-grade oils below.
1) Half-fill the bottle with carrier oil (about 1 teaspoon).
2) BASE: patchouli 2 drops, vetiver 1, vanilla 2, white musk 2.
3) HEART: May rose 3, jasmine 3, lychee 1.
4) TOP: Sicilian orange 4, bergamot (FCF) 2 (20 drops total).
5) Top up with carrier to the shoulder, press the roller ball in, roll between palms 30 seconds. Dab on wrists/neck: orange-bergamot, rose-jasmine-lychee heart, patchouli-vetiver-vanilla-musk dry-down.
Fix-it drops: too sharp +1 vanilla; too sweet +1 bergamot; fades fast +1 white musk. Patch-test first."""

assert 1 <= len(ENTRY) <= 800, f"entry must be 1-800 chars, got {len(ENTRY)}"

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
print(f"wrote {len(ENTRY)} characters to {out}")
