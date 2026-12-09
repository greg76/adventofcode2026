# https://adventofcode.com/2026/day/9

from pathlib import Path

TRACES = {"TR": "L", "TB": "|", "TL": "J", "LR": "-", "BL": "7", "BR": "F"}

BASE_PRINT_TIME_US = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
COLUMN_WEIGHT = 1000


def resolve(map_str: str):

    elfmap = [list(line) for line in map_str.strip().splitlines()]
    h = len(elfmap)
    w = len(elfmap[0])
    changed = True
    while changed:
        changed = False
        for y in range(h):
            for x in range(w):
                if elfmap[y][x] != ".":
                    continue

                neighbours = {
                    direction: elfmap[y + dy][x + dx]
                    for direction, dx, dy in (
                        ("T", 0, -1),
                        ("R", 1, 0),
                        ("B", 0, 1),
                        ("L", -1, 0),
                    )
                    if 0 <= x + dx < w and 0 <= y + dy < h
                }

                required = []
                possible = []
                # This order matches the direction pairs in TRACES.
                for direction, connecting_tiles in (
                    ("T", "|F7"),
                    ("B", "|LJ"),
                    ("L", "-FL"),
                    ("R", "-J7"),
                ):
                    tile = neighbours.get(direction)
                    if tile == ".":
                        possible.append(direction)
                    elif tile is not None and tile in connecting_tiles:
                        required.append(direction)
                        possible.append(direction)

                if len(required) == 2:
                    key = "".join(required)
                elif len(possible) == 2:
                    key = "".join(possible)
                else:
                    continue

                elfmap[y][x] = TRACES[key]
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


def printmap(elfmap: list[list[str]]):
    for line in elfmap:
        print("".join(line))


def main() -> None:
    input_path = Path(__file__).with_name("day09.txt")
    fixed = resolve(input_path.read_text())
    print(f"Print duration: {print_duration(fixed)} microseconds")


if __name__ == "__main__":
    main()
