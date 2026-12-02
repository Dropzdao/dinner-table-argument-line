"""The Dinner Table Argument Line.

Writes one plain-text sentence -- an unpopular food opinion -- to
/output/entry.txt. Deterministic, no network, no randomness.
"""

import os

ENTRY_LINE = "A burger eaten with a knife and fork is not a burger, it is a salad that lost its way and gave up."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
