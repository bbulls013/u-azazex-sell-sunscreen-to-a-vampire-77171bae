"""Sell Sunscreen to a Vampire: one deterministic line for /output/entry.txt.

The bounty asks for a single line, at most 199 characters, that sells
sunscreen to a vampire. A judge compares lines two at a time and rewards
the funnier, more convincing and more original line, with both the
sunscreen and the vampire unmistakable in it.

Angle chosen here: skip the stock coffin, mirror and garlic jokes. The
vampire's real problem in this line is social, not gothic: centuries of
only being available after dark have left him single. Sunscreen is sold
as the thing that finally buys him a daytime date.
"""

import os

# Candidate lines drafted for this entry, kept so the choice is auditable.
CANDIDATES = [
    "Hunters don't check fangs, vampire, they check for skin that has not "
    "seen daylight in 600 years. Sunscreen lets you tan like a mortal: "
    "blend in, live forever.",
    "Eight centuries of night shifts, zero sunrises. Vampire, one tube of "
    "sunscreen gives you daylight back: no flames, just brunch.",
    "You are immortal, not invincible: one beach day ends 600 years. "
    "Sunscreen SPF 100 keeps the forever and loses the fire.",
    "'Only free after dark' is why your dating profile is 400 years old, "
    "vampire. Sunscreen SPF 100 buys you a sunrise date: no flames, "
    "just brunch.",
]

# The dating-profile line is the funniest of the set: a specific,
# human cost of being a vampire, fixed by one tube of sunscreen. It was
# rewritten once sharper after the first run: the quoted bio line up
# front, and "just brunch" as the closing beat instead of a flat ending.
ENTRY = CANDIDATES[3]

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def main():
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(line)} chars, over {MAX_CHARS}")
    lowered = line.lower()
    if "sunscreen" not in lowered or "vampire" not in lowered:
        raise SystemExit("entry line must name both sunscreen and vampire")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
