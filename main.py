"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe (v2).

Second pass: the recipe is laid out as labelled note groups plus numbered
steps a first-timer can follow, the output directory can be redirected
with MAKEFUN_OUTPUT_DIR for local runs, and the competition gate
(1-800 UTF-8 characters) is asserted before anything is written.
"""

import os
from pathlib import Path

LINES = [
    "Kitchen La Vie Est Belle (inspired-by, 30.0 g). Need: 0.1 g scale, clean glass, dark bottle, fragrance oils.",
    "Top: blackcurrant 0.4 g, pear 0.5 g.",
    "Heart: iris 0.6 g, jasmine 0.7 g, orange blossom 0.5 g.",
    "Base: praline 0.9 g, vanilla 0.8 g, patchouli 0.4 g, tonka bean 0.2 g.",
    "Perfumer's alcohol 25.0 g (5.0 g scent + 25.0 g = 30.0 g).",
    "1) Tare the glass on the scale. Weigh in base, then heart, then top, taring after each ingredient.",
    "2) Add the alcohol, stir 1 minute, funnel into the bottle, label the date.",
    "3) Macerate 3 weeks cool and dark: shake daily in week 1, then weekly. If cloudy, coffee-filter it and rest 2 days.",
    "Juicy pear-blackcurrant, powdery iris, white flowers, warm praline-vanilla drydown.",
    "Patch-test one drop on your inner elbow; wait 24 hours before wearing it.",
]

RECIPE = "\n".join(LINES)


def check_gate(text: str) -> None:
    """Mirror the sealed gate: UTF-8 text of 1 to 800 characters."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 800, f"entry is {len(text)} characters, gate is 1-800"
    text.encode("utf-8")


def output_path() -> Path:
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    check_gate(RECIPE)
    output_path().write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
