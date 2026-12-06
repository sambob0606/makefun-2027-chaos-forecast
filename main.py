"""The 2027 Chaos Forecast Open: write one forecast line to /output/entry.txt."""

import os

FORECAST = (
    "2027: the food-bank line wraps the block, eggs hit $14, and a nurse "
    "pawns her ring, whispering, 'Rent is due Friday.'"
)


def main() -> None:
    line = FORECAST.strip()
    assert 1 <= len(line) <= 140, f"forecast must be 1-140 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
