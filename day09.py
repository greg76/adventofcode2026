# https://adventofcode.com/2026/day/9

from pathlib import Path

# letters in the key must be in alphabetical order
TRACES = {"RT": "L", "BT": "|", "LT": "J", "LR": "-", "BL": "7", "BR": "F"}

# Each rule gives a direction, its offset, and the tiles that connect back.
NEIGHBOUR_RULES = (
    ("T", 0, -1, "|F7"),
    ("R", 1, 0, "-J7"),
    ("B", 0, 1, "|LJ"),
    ("L", -1, 0, "-FL"),
)

BASE_PRINT_TIME_US = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
COLUMN_WEIGHT = 1000


def resolve(map_str: str) -> list[list[str]]:
    elfmap = [list(line) for line in map_str.strip().splitlines()]
    h = len(elfmap)
    w = len(elfmap[0])
    changed = True
    while changed:
        changed = False
        for y, row in enumerate(elfmap):
            for x in range(w):
                if row[x] == ".":
                    required = []
                    unknown = []
                    for direction, dx, dy, connecting_tiles in NEIGHBOUR_RULES:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < w and 0 <= ny < h:
                            tile = elfmap[ny][nx]
                            if tile == ".":
                                unknown.append(direction)
                            elif tile in connecting_tiles:
                                required.append(direction)

                    if len(required) == 2:
                        connections = required
                    elif len(required) + len(unknown) == 2:
                        connections = required + unknown
                    else:
                        continue

                    row[x] = TRACES["".join(sorted(connections))]
                    changed = True

    return elfmap


def print_duration(elfmap: list[list[str]]) -> int:
    """Return the total print time of all known traces in microseconds."""
    total = 0
    for y, row in enumerate(elfmap):
        for x, tile in enumerate(row):
            position_factor = 1 + y + COLUMN_WEIGHT * x
            total += BASE_PRINT_TIME_US.get(tile, 0) * position_factor
    return total


def main() -> None:
    input_path = Path(__file__).with_name("day09.txt")
    fixed = resolve(input_path.read_text())
    print(f"Print duration: {print_duration(fixed)} microseconds")


if __name__ == "__main__":
    main()
