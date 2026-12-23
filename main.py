"""Washing machine one-line excuse entry."""

import os

LINE = (
    "You've fed me three coins, two hairpins, and a bra wire through my "
    "door seal, so on Drain & Spin I chose the left polka-dot sock for dessert."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
