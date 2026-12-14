"""Write one bathroom-mirror sticky note to /output/entry.txt.

Three small, specific acts of domestic care are listed plainly, then
the final clause reframes them as love. The humour comes from how
unromantic the evidence is, and the warmth from how real it feels.
"""

import os

NOTE = (
    "I replaced the empty toilet roll, capped your toothpaste, "
    "and saved you the last slice of cake \u2014 if that's not love, "
    "I don't know what is."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
