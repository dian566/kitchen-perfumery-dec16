#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "Kitchen Perfumery: Inspired-by Bleu
de Chanel Perfume Recipe".

One short DIY perfume recipe in grams, notes only from the public list
(lemon, grapefruit, mint, ginger, cedarwood, sandalwood, incense),
with mixing and maceration steps and a patch-test safety note.
Written to /output/entry.txt. Deterministic: no randomness, no clock,
no network, no input.

The blend is a 30 g batch at 15% fragrance oils in perfumer's
alcohol, a normal home eau de parfum strength. The pyramid leans
woody, like its inspiration: a bright lemon-mint opening, a
grapefruit-ginger heart, and a heavier cedarwood, sandalwood and
incense base that anchors the citrus so it does not vanish in an
hour. Every weight is a multiple of 0.05 g, so a cheap 0.01 g
kitchen scale can actually measure it.
"""

from pathlib import Path

ENTRY = (
    "Bleu Kitchen (30 g, 15% eau de parfum)\n"
    "Top: lemon 0.75 g, mint 0.25 g. Heart: grapefruit 0.70 g, "
    "ginger 0.40 g. Base: cedarwood 0.90 g, sandalwood 0.80 g, "
    "incense 0.70 g. Oils total 4.50 g; add 25.50 g perfumer's alcohol.\n"
    "1) In a clean glass bottle on a 0.01 g scale, weigh the base oils "
    "first, then heart, then top; swirl after each layer.\n"
    "2) Pour in the alcohol slowly, cap, and shake 30 seconds until clear.\n"
    "3) Macerate 14 days in a cool dark cupboard; shake gently daily for "
    "week 1, then leave still. Rest 48 hours, coffee-filter only if "
    "cloudy, then bottle.\n"
    "Patch test: dab one drop of the finished, diluted perfume inside "
    "your elbow, wait 24 hours, and do not wear it if redness or itching "
    "appears; keep off broken skin and away from eyes."
)
OUT_FILE = Path("/output/entry.txt")
LIMIT = 800  # the bounty gate: UTF-8 text of 1 to 800 characters


# The recipe's arithmetic, kept beside the prose so the two cannot
# drift apart: note weights in grams, grouped by pyramid layer.
TOP = {"lemon": 0.75, "mint": 0.25}
HEART = {"grapefruit": 0.70, "ginger": 0.40}
BASE = {"cedarwood": 0.90, "sandalwood": 0.80, "incense": 0.70}
ALCOHOL_G = 25.50
PUBLIC_NOTES = {"lemon", "grapefruit", "mint", "ginger",
                "cedarwood", "sandalwood", "incense"}


def check(text: str) -> str:
    """Refuse anything the bounty gate or the brief would reject.

    Beyond the gate (UTF-8, 1 to 800 characters, not only white
    space), the brief wants gram weights from the public note list,
    mixing and maceration steps, and one patch-test safety note at
    the end. So verify every public note appears with its weight,
    the oils really total 4.50 g, oils plus alcohol really make the
    stated 30 g at 15%, the base outweighs the top (the woody anchor
    is the point of the blend), and the patch test closes the text.
    """
    if not text.strip() or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    notes = {**TOP, **HEART, **BASE}
    if set(notes) != PUBLIC_NOTES:
        raise ValueError("recipe must use exactly the public note list")
    for note, grams in notes.items():
        if f"{note} {grams:.2f} g" not in text:
            raise ValueError(f"entry must state {note} at {grams:.2f} g")
        if round(grams * 20) != grams * 20:
            raise ValueError(f"{note} weight must be measurable in 0.05 g steps")
    oils = sum(notes.values())
    if abs(oils - 4.50) > 1e-9 or "Oils total 4.50 g" not in text:
        raise ValueError("oils must total the stated 4.50 g")
    if abs(oils + ALCOHOL_G - 30.00) > 1e-9:
        raise ValueError("oils plus alcohol must make the stated 30 g")
    if abs(oils / (oils + ALCOHOL_G) - 0.15) > 1e-9:
        raise ValueError("concentration must be the stated 15%")
    if sum(BASE.values()) <= sum(TOP.values()):
        raise ValueError("the woody base must outweigh the citrus top")
    for beat in ("weigh the base oils", "Pour in the alcohol",
                 "Macerate 14 days", "cool dark cupboard"):
        if beat not in text:
            raise ValueError(f"steps must include: {beat}")
    if not text.rsplit("\n", 1)[-1].startswith("Patch test:"):
        raise ValueError("entry must end with the patch-test safety note")
    if "wait 24 hours" not in text or "redness or itching" not in text:
        raise ValueError("patch test must say how long and what to watch for")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    return text


def main() -> int:
    recipe = check(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(recipe, encoding="utf-8")
    print(recipe)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
