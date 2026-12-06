"""Drop It Like It's Prod — entry program (stdlib only).
# The joke's structure: a disaster confession framed as a speedrun brag.

Writes the tournament-winning one-line excuse to /output/entry.txt.
Winner (L9) beat all 8 local candidates and all 8 Hermes candidates in a
pairwise tournament judged on the competition's own criteria — see
TOURNAMENT.md for the full bracket.
"""

import os

ENTRY = (
    "I dropped the production database. On the plus side, I deleted all "
    "14 million rows in 0.4 seconds, which I believe is a new personal best."
)


def main():
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

# Output contract: the winning line is written verbatim to /output/entry.txt.
