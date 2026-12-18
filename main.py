#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula - make.fun entry.

Writes one cold brew concentrate recipe (at most 180 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set
for local testing. Pure Python standard library, deterministic, offline.

The formula, and why each number is there:
- 120g coffee to 600g water is a 1:5 concentrate, the standard
  barista strength: strong enough to dilute 1:2 and still taste
  like coffee, not so strong it turns muddy.
- Breadcrumb-coarse grounds extract slowly and evenly in cold water,
  which keeps harsh bitter compounds out of the cup.
- 14 hours in the fridge is the sweet spot before over-extraction
  at this strength.
- Paper filtering without squeezing leaves the bitter fines behind.
- Diluting 1:2 with milk or water over ice is the scalable serve:
  any glass size keeps the same balance.
- 0.5g of salt is the pro secret: sodium suppresses bitterness
  perception without making the coffee taste salty.
"""
import os
import sys

RECIPE = (
    "120g breadcrumb-coarse coffee+600g cold filtered water (1:5), "
    "1L jar; stir, lid, fridge 14h. Paper-filter, never squeeze. "
    "Dilute 1:2 milk/water on ice. 0.5g salt cuts bitterness."
)
MAX_CHARS = 180
REQUIRED = ["120g", "600g", "1:5", "14h", "1:2", "0.5g salt"]


def problems_with(text):
    """Gate problems for a candidate recipe; empty list means valid."""
    found = []
    if not text.strip():
        found.append("empty or whitespace only")
    if len(text) > MAX_CHARS:
        found.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    if text != text.strip():
        found.append("leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        found.append("more than one line")
    if any(ord(ch) < 32 for ch in text):
        found.append("control character")
    if "http://" in text or "https://" in text:
        found.append("contains a link")
    for token in REQUIRED:
        if token not in text:
            found.append("missing required detail: " + token)
    return found


def check():
    print("chars:", len(RECIPE), "(limit %d)" % MAX_CHARS)
    print("words:", len(RECIPE.split()))
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "recipe.txt"), encoding="utf-8") as fh:
        saved = fh.read().rstrip("\n")
    print("recipe.txt matches RECIPE:", saved == RECIPE)
    found = problems_with(RECIPE)
    if saved != RECIPE:
        found.append("recipe.txt mismatch")
    if found:
        print("CHECK FAIL:", "; ".join(found))
        return 1
    print("CHECK OK")
    return 0


def main(argv):
    if "--check" in argv:
        return check()
    found = problems_with(RECIPE)
    if found:
        print("refusing to write invalid recipe:", "; ".join(found),
              file=sys.stderr)
        return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
