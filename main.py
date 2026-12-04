#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Entry: "The Last-Egg Breakfast Fried Rice" — a real, cookable student
breakfast built entirely from whatever is left in the fridge: cold
leftover rice, the last egg, a wilting onion, frozen peas and soy sauce.
One pan, ten minutes, no shopping trip, no fancy equipment.

Running this file writes the full recipe to /output/entry.txt.
"""

import os

TITLE = "The Last-Egg Breakfast Fried Rice"
SUBTITLE = "A fridge-raid student breakfast: one pan, ten minutes, zero shopping"

META = {
    "prep": "5 minutes",
    "cook": "8 minutes",
    "total": "13 minutes",
    "serves": "1 hungry student (easily doubled)",
    "cost": "about $1.20 per serving",
    "equipment": "1 frying pan, 1 spatula or wooden spoon, 1 bowl, 1 mug",
}

# Everything below is a genuine fridge-raid ingredient: the kind of thing
# that is actually sitting in a student fridge on a Sunday morning.
INGREDIENTS = [
    ("1 mug", "cold leftover rice (day-old is best; fresh rice goes mushy)"),
    ("1", "egg — the last one, use it well"),
    ("1/2", "onion, any colour, diced (or 2 spring onions if you have them)"),
    ("1 small handful", "frozen peas (or sweetcorn, or any frozen veg)"),
    ("1 tbsp", "soy sauce (light or dark, whatever the flat shares)"),
    ("1 tbsp", "cooking oil (or the butter scraped from the end of the block)"),
    ("1 pinch", "chilli flakes or a dash of hot sauce, optional but recommended"),
    ("1 pinch", "salt and black pepper"),
]

# Optional raid upgrades: only add these if they are already in the fridge.
# Never buy anything specially for this recipe — that defeats the raid.
OPTIONAL = [
    "a rasher of bacon or a sliced sausage, chopped",
    "a heel of cheese, grated over the top at the end",
    "half a sad tomato, diced in with the onion",
    "a spoonful of kimchi or pickles on the side",
]

STEPS = [
    "Crack the egg into the mug and beat it with a fork, plus a pinch of "
    "salt. This is your only bowl-washing shortcut: the mug is the bowl.",
    "Heat the oil in the frying pan over medium-high heat. When it shimmers, "
    "pour in the egg and scramble it for 30 seconds until just set, then "
    "scoop it out onto a plate. Don't overcook it — it goes back in later.",
    "In the same pan, fry the diced onion for 2 minutes until soft and "
    "starting to brown at the edges. If you raided bacon or sausage, fry it "
    "here with the onion.",
    "Tip in the cold rice and the frozen peas. Break up any rice clumps with "
    "the spatula and fry for 3 minutes, stirring, until the rice is hot all "
    "the way through and starting to crisp in places.",
    "Splash in the soy sauce around the edge of the pan (it sizzles and "
    "caramelises), then stir everything together for 1 minute.",
    "Return the scrambled egg to the pan, break it into ribbons, and toss "
    "everything together for 30 seconds. Season with pepper and chilli "
    "flakes or hot sauce.",
    "Tip it straight onto a plate (or eat it from the pan — no judgement, "
    "it's a student breakfast). Grate any raided cheese over the top while "
    "it's still steaming.",
]

TIPS = [
    "Day-old rice is the secret: fresh, warm rice steams and turns to mush. "
    "If your only rice is fresh, spread it on a plate and chill it for "
    "10 minutes first.",
    "No soy sauce? A pinch of salt plus a splash of Worcestershire sauce, "
    "or even a crumbled stock cube, does the job.",
    "No egg? The recipe still works — fry the rice a minute longer and "
    "finish with a spoonful of peanut butter stirred through.",
    "Scale it: this recipe doubles cleanly for a flatmate. Triple it and "
    "you need a wok, not a frying pan.",
    "Cost check: rice ~$0.30, egg ~$0.40, onion ~$0.15, peas ~$0.15, "
    "soy sauce and oil ~$0.20. Total about $1.20 — well under a $5 budget.",
]


def render_recipe() -> str:
    """Render the full recipe as plain text for /output/entry.txt."""
    lines = []
    lines.append(TITLE)
    lines.append("=" * len(TITLE))
    lines.append("")
    lines.append(SUBTITLE)
    lines.append("")
    for key, value in META.items():
        lines.append(f"{key.capitalize()}: {value}")
    lines.append("")
    lines.append("Ingredients (fridge-raid only — nothing bought specially)")
    lines.append("-" * 60)
    for amount, item in INGREDIENTS:
        lines.append(f"- {amount} {item}")
    lines.append("")
    lines.append("Optional raid upgrades (only if already in the fridge)")
    lines.append("-" * 60)
    for extra in OPTIONAL:
        lines.append(f"- {extra}")
    lines.append("")
    lines.append("Method")
    lines.append("-" * 60)
    for i, step in enumerate(STEPS, 1):
        lines.append(f"{i}. {step}")
    lines.append("")
    lines.append("Student tips")
    lines.append("-" * 60)
    for tip in TIPS:
        lines.append(f"- {tip}")
    lines.append("")
    lines.append("Why this is a real fridge raid: every ingredient is a "
               "leftover or a cupboard staple, the whole thing costs about "
               "a dollar, it takes thirteen minutes from hungry to eating, "
               "and it uses exactly one pan plus one mug to wash up.")
    return "\n".join(lines) + "\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = render_recipe()
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

