#!/usr/bin/env python3
"""Write one short thank-you text to /output/entry.txt.

The program is deterministic and needs no network: the text is fixed
in this file and written out unchanged on every run.
"""

import os

TEXT = (
    "You have read a hundred thank-yous today, and they must all blur "
    "together by now, each one true and each one the same. So here is "
    "something different: not another thank-you added to the pile, but "
    "a minute given back to you.\n"
    "\n"
    "Somewhere, a person sat down and thought of you -- not as a score, "
    "not as a gate, but as a reader at the end of a long day, your "
    "attention tired from holding so many voices at once. They pictured "
    "a kettle that clicked off a little while ago, the kitchen still "
    "warm, a cup waiting on the counter, nobody in a hurry.\n"
    "\n"
    "Nothing is asked of you here. You can put this down, breathe, and "
    "let the quiet settle. The cup is still warm. And when you pick the "
    "next one up, may it be a little easier -- because for once, a text "
    "wanted nothing from you except to be read slowly, and to leave you "
    "lighter than it found you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
