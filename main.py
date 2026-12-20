#!/usr/bin/env python3
"""Write the overnight oats entry text for the make.fun judge."""
import os

ENTRY = """Blueberry-lemon cafe oats, 1 bowl (~$1.35)
50g rolled oats, 10g chia, 1g cinnamon, 1g salt
120ml milk, 100g Greek yogurt, 10g honey, 2ml vanilla, 2g lemon zest
Stir in a jar; fridge overnight.
Top with 80g thawed frozen blueberries + juice, 15g granola. Thick, creamy, crunchy."""

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
