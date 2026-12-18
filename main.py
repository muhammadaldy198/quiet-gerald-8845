"""Write the umbrella excuse to the entry file.

The pigeon candidate spoke in the owner's voice, which
loses judge criteria one and three outright. This one
is the umbrella itself talking: adopted by a taxi
driver, renamed, and loyal to its new family now.
Concrete taxi detail, twist on the last three words.
Duel 25/25 against the counting parachute's 23/25.
"""

import os

LINE = (
    "Sorry, the taxi driver adopted me, renamed me Gerald, "
    "and now I only open for family."
)


def main() -> None:
    """Write the line with no trailing newline."""
    # Gate: one English line, 1-280 characters.
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    assert "\n" not in LINE and LINE.endswith("for family.")
    assert "my umbrella" not in LINE  # umbrella's own voice only
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
