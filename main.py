#!/usr/bin/env python3
"""One Pan, One Perfect Omelette - make.fun entry.

Writes one complete omelette recipe as plain text to
/output/entry.txt (or $MAKEFUN_OUTPUT/entry.txt when set).
Standard library only; Python 3.12 compatible.
"""

import hashlib
import os

ENTRY = """THE GOLDEN ONE-PAN OMELETTE (Serves 1)
Ingredients: 3 large eggs, 1 tbsp milk, 1/4 tsp salt, pinch of pepper, 1 tbsp butter, 30 g cheddar, 2 tbsp diced tomato, 1 tbsp chives.
1. Beat eggs with milk, salt and pepper for 20 seconds until streaky.
2. Melt butter in a 20 cm non-stick pan over medium heat, about 1 minute, until foaming.
3. Pour in eggs. Stir slowly for 20 seconds, then let the base set 30 seconds.
4. Scatter cheddar and tomato over one half. Cook 1 minute on medium-low until the top is set and glossy.
5. Fold the empty half over, slide onto a warm plate, rest 30 seconds, scatter chives.
Variations: (1) Mushroom & Swiss: swap cheddar for 40 g sauteed mushrooms + 20 g Swiss. (2) Smoky Spanish: add 30 g diced chorizo and a pinch of smoked paprika, skip the tomato.
Tips: (1) Use room-temperature eggs, out 10 minutes early. (2) Take the pan off 30 seconds early; carryover heat finishes it. (3) Never use high heat: it turns eggs rubbery; medium-low keeps them golden and soft."""

MIN_CHARS = 1
MAX_CHARS = 1000


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Guard: the gate requires UTF-8 text of 1 to 1000 characters,
    # not only white space.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    assert text.strip(), "entry is empty or only white space"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        "entry length %d outside %d..%d" % (len(text), MIN_CHARS, MAX_CHARS)
    )
    # Guard: the recipe must contain every required part.
    for section in ("Ingredients:", "Variations:", "Tips:"):
        assert section in text, "entry is missing section %r" % section
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print("wrote %s (%d characters, sha256 %s)" % (path, len(text), digest))


if __name__ == "__main__":
    main()
