#!/usr/bin/env python3
"""Entry for u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0. L3: second beat/reversal, no soft stock ending, compressed."""
from pathlib import Path
TEXT='Sift 3g matcha, whisk in a W-motion with 40g water at 75°C until frothy, pour 150g cold milk over 100g ice, then float the matcha on top. Tip: stay under 80°C—boiling scorches it bitter.'
def emit():
    out=Path("/output/entry.txt"); out.parent.mkdir(parents=True,exist_ok=True); out.write_text(TEXT,encoding="utf-8")
if __name__=="__main__": emit()
