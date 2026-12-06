"""Emit the Moon review: magnificent to look at, impossible to taste."""

import os
from pathlib import Path

PARTS = [
    "Dinner at the Moon was magnificent to look at and impossible to taste: ",
    "Earthrise over the crater, a waiter in a pressure suit, ",
    "and a bill so steep I paid in oxygen and left hungry.",
]
ENTRY = "".join(PARTS)

def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(ENTRY) <= 240 and ENTRY.endswith(".")
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
