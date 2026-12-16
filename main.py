#!/usr/bin/env python3
"""Entry generator: a three-ingredient snack for 2 AM.

The trick is temperature contrast inside a single mug. Frozen
blueberries go into the microwave first and collapse into a hot,
jammy sauce; cold Greek yogurt lands on top of them, and crushed
graham crackers finish it with crunch. Warm jam, cold tang, and
buttery crumbs read as cheesecake, with no oven involved and
almost nothing to wash afterwards.
"""

import os

# The recipe, kept in four blocks -- title, ingredients, method,
# and the closing pitch -- so each part is easy to proofread.
TITLE = "Blueberry Cheesecake Cup (2 AM, one mug)"

INGREDIENTS = """Ingredients (exactly three):
1. Frozen blueberries
2. Greek yogurt
3. Graham crackers"""

METHOD = """Microwave a handful of blueberries in a mug for 40 seconds, until
they burst into a hot, jammy sauce. Spoon cold Greek yogurt over
the berries. Crush two graham crackers over the top."""

CLOSING = """Eat it straight from the mug with one spoon: warm blueberry jam,
cold tangy yogurt, buttery crunch. It tastes like cheesecake,
needs no oven, and leaves almost nothing to wash."""


def build_recipe():
    """Join the blocks with blank lines and check the result.

    Two guards: the ingredient list must name exactly three
    items (the contest's whole point), and the finished text
    must stay at the approved 491 bytes.
    """
    listed = [line for line in INGREDIENTS.splitlines()
              if line[:2] in ("1.", "2.", "3.")]
    assert len(listed) == 3, f"expected 3 ingredients, got {len(listed)}"
    recipe = "\n\n".join([TITLE, INGREDIENTS, METHOD, CLOSING]) + "\n"
    size = len(recipe.encode("utf-8"))
    assert size == 491, f"expected 491 bytes, got {size}"
    return recipe


def emit(recipe):
    """Save the recipe as entry.txt under the output directory.

    The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets a
    local run redirect that folder somewhere harmless instead.
    """
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(recipe)
    return path


if __name__ == "__main__":
    emit(build_recipe())
