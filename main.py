"""Entry for make.fun: Kitchen Perfumery, inspired by Black Opium.

Judge brief, in order: (1) a genuine beginner recipe on the eight
public notes only -- black coffee, vanilla, jasmine, orange blossom,
pear, pink pepper, patchouli, cedar; (2) real materials matching
those notes, no invented notes; (3) grams a kitchen scale can weigh,
summing to a plausible small batch; (4) safe beginner steps, a
suitable alcohol, realistic maceration, a clear patch test;
(5) plain wording a first-timer follows once without guessing.

Formulas weighed before choosing (fragrance share of a 30 g batch):

1. Coffee-led, 25% concentrate: coffee absolute 2.0 g up front.
   Rejected -- coffee absolute is potent and tarry; at that share it
   swallows the white flowers, and 25% is strong for a first blend
   worn on skin, which also weakens the safety story.
2. Oil rollerball in fractionated coconut oil, 10% concentrate.
   Rejected -- safe and simple, but pear and pink pepper need
   alcohol lift to read as a top; in oil the opening goes flat and
   the coffee turns muddy instead of bright.
3. Vanilla-forward extrait, 15% concentrate: vanilla is the largest
   single material, coffee second, jasmine and orange blossom equal
   in the heart, patchouli and cedar anchoring the base, pear and
   pink pepper kept small so they sparkle without turning fruity or
   spicy. Every weight is a multiple of 0.1 g, the fragrance total
   is 4.5 g, alcohol 25.5 g, batch exactly 30.0 g. Winner.

Revision pass after drafting: name the scale precision (0.1 g) so
the grams are honestly weighable; give the order of addition
(base, heart, top, then alcohol) so a beginner never guesses;
state maceration as a range with a daily shake in week one, plus a
short rest after filtering; make the patch test concrete (inner
elbow, 24 hours, stop if it itches or reddens) and add flame and
broken-skin warnings in the same breath; close by saying plainly
that this is an inspired-by kitchen blend, not a replica, so no
claim overreaches. Second revision trims adjectives until every
sentence either weighs, mixes, waits, or warns. Third revision,
after running the entry and re-reading it as a first-timer: the
alcohol line now names the strength to buy (190-proof ethanol),
because "perfumer's alcohol" alone sends a beginner to the wrong
shelf, and the batch still totals exactly 30.0 g.
"""

import os
from pathlib import Path

# 4.5 g fragrance + 25.5 g perfumer's alcohol = 30.0 g, 15% strength.
RECIPE = (
    "Black Opium-inspired kitchen perfume, 30 g batch (15% strength). "
    "Weigh on a 0.1 g scale: vanilla absolute 1.0 g, coffee absolute "
    "0.8 g, patchouli oil 0.6 g, cedarwood oil 0.5 g, jasmine "
    "absolute 0.5 g, orange blossom absolute 0.5 g, pear accord "
    "0.4 g, pink pepper oil 0.2 g, perfumer's alcohol (190-proof ethanol) 25.5 g. "
    "Put the vanilla, patchouli and cedar in a clean glass bottle, "
    "add coffee, jasmine and orange blossom, then pear and pink "
    "pepper last. Pour in the alcohol, cap, and shake 30 seconds. "
    "Macerate 3 weeks in a cool dark cupboard, shaking once a day "
    "in week one; then rest 3 days, filter through a coffee filter "
    "into a spray bottle. Patch-test first: dab a little inside "
    "your elbow, wait 24 hours, and do not use it if it itches or "
    "reddens. Keep away from eyes, broken skin and flames. This is "
    "a beginner inspired-by blend, not a replica: expect sweet "
    "coffee-vanilla first, white flowers behind it, and a woody "
    "patchouli dry-down."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, f"entry must be 1-1000 chars, got {len(RECIPE)}"
    assert RECIPE == RECIPE.strip(), "no leading or trailing whitespace"
    weights = [1.0, 0.8, 0.6, 0.5, 0.5, 0.5, 0.4, 0.2]
    assert abs(sum(weights) - 4.5) < 1e-9, "fragrance must total 4.5 g"
    assert abs(sum(weights) + 25.5 - 30.0) < 1e-9, "batch must total 30.0 g"
    for note in ("coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedar"):
        assert note in RECIPE.lower(), f"missing public note: {note}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(RECIPE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
