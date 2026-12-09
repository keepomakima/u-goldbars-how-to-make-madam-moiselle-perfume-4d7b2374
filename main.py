"""make.fun entry: How to Make Madam Moiselle Perfume.

Writes one short DIY perfume recipe to entry.txt in the output
directory: an original 'inspired by' recreation of the Madam Moiselle
scent from its public notes, as a 15 ml EDP at 20% oils.

Design (from the published judge brief, criteria in order):
1. Fidelity to the scent profile: all 14 public notes are used
   (top: sweet orange, mandarin, bergamot, orange blossom; heart:
   Turkish rose, jasmine, ylang-ylang, mimosa; base: patchouli,
   white musk, vanilla, vetiver, tonka, opoponax) in realistic
   perfumery ratios -- top 25% / heart 40% / base 35% of the
   concentrate -- instead of equal drops or a partial note list.
2. Steps that can be followed: every amount is counted (60 drops,
   1 drop ~ 0.05 ml, 12 ml perfumer's alcohol), the build order is
   fixed (base, then heart, then top), and maceration is a dated
   protocol (4 weeks, chill 24 h, filter, rest 48 h), not "wait a while".
3. Safety and clarity: bergamot must be FCF (bergapten-free) because
   regular bergamot is phototoxic; the 20% oil cap is stated; a
   24-hour patch test is a numbered step; never spray on broken skin
   or before sunbathing.

Stdlib-only (os, sys); no network; deterministic.
"""

import os
import sys

RECIPE = """Madam Moiselle at Home — 15 ml EDP, 20% oils.

Concentrate (60 drops, 1 drop ≈ 0.05 ml):
Top — sweet orange 6, mandarin 4, bergamot FCF 3, orange blossom 2.
Heart — Turkish rose 6, jasmine 6, ylang-ylang 7, mimosa 5.
Base — patchouli 6, vanilla 5, vetiver 3, tonka 3, white musk 3, opoponax 1.

1. Drop base notes into a 15 ml amber bottle, then heart, then top — heaviest first, so nothing volatile escapes.
2. Add 12 ml perfumer's alcohol. Cap and swirl 30 seconds.
3. Macerate 4 weeks in a cool, dark cupboard; swirl daily the first week, then leave it alone.
4. Chill 24 hours, filter through a coffee filter into a clean bottle. Rest 48 hours.
5. Patch-test on your inner arm; wait 24 hours before wearing.

Safety: bergamot must be FCF (bergapten-free) — regular bergamot turns skin sun-sensitive. Never spray on broken skin or before sunbathing; never exceed 20% oils.

One spray: bright orange peel first, then rose and jasmine in full bloom, drying down to vanilla, patchouli and a clean white-musk hum — her, but yours.
"""


def main():
    out_dir = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("wrote %s (%d bytes)" % (path, len(RECIPE.encode("utf-8"))))


if __name__ == "__main__":
    main()
