"""Name a tiny invented holiday for today (max 140 characters).

Draft variants considered:

1. "National Pocket Sunshine Day: slip a kind note into a stranger's
   day — a text, a sticky note, or the tip you almost kept."
   Critique: sweet and doable, but "pocket sunshine" is a familiar
   greeting-card phrase, so the name is less ownable / memorable.

2. "National Second Cup Day: make your drink twice, give the second
   to someone nearby, and ask what tiny thing went right for them."
   Critique: warm and concrete, but needs someone nearby, so it is
   not doable for everyone today; "second cup" also reads as coffee.

3. "National Tiny Triumph Day: name one small thing you finished
   today, toast it with tea, and text someone who helped you get there."
   Critique: alliterative, instantly understood, doable alone in two
   minutes, and the text turns a solo win into a shared one. Winner.

The winning line uses 129 of 140 characters (92%): no filler, a
memorable name up front, and a celebration anyone can do today.
Revision: kept "toast it with tea" over "celebrate it" — a raised
mug is a picture you can see, and pictures are what people repeat.
"""

import os

LINE = (
    "National Tiny Triumph Day: name one small thing you finished "
    "today, toast it with tea, and text someone who helped you get there."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
