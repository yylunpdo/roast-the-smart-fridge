"""Roast the Smart Fridge: One Line, Best Laugh Wins.

Writes a single roast line (at most 160 characters) about a smart
fridge to /output/entry.txt. Pure standard library, deterministic:
running it twice produces byte-identical output.
"""

import os

ROAST = (
    "My smart fridge refused to dispense ice until I installed a "
    "firmware update, so now even my water has a loading screen "
    "and a subscription."
)

MAX_CHARS = 160


def main():
    assert len(ROAST) <= MAX_CHARS, (
        "roast is %d characters, over the %d limit" % (len(ROAST), MAX_CHARS)
    )
    assert "\n" not in ROAST, "roast must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    # Round-trip check: the file must hold exactly one non-empty line,
    # still within the limit, so a stray newline can never slip in.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        lines = [line for line in f.read().splitlines() if line.strip()]
    assert len(lines) == 1, "entry.txt must hold exactly one roast line"
    assert len(lines[0]) <= MAX_CHARS, "written line exceeds the limit"
    print(ROAST)
    print("characters: %d (limit %d)" % (len(ROAST), MAX_CHARS))


if __name__ == "__main__":
    main()
