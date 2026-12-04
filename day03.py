# https://adventofcode.com/2026/day/3

import re
from itertools import combinations


def parse_rows(rows: str) -> list[tuple[int, int]]:
    lines = [line.strip() for line in rows.strip().splitlines()]
    coords = [
        (m.start(), y) for y, line in enumerate(lines) for m in re.finditer("#", line)
    ]
    return coords


def count_squares(rows: str) -> tuple[int, int]:
    tree_coords = parse_rows(rows)
    trees = set(tree_coords)
    total_squares = grid_squares = 0

    for t1, t2 in combinations(tree_coords, 2):
        if t2[0] > t1[0]:
            dx = t2[0] - t1[0]
            dy = t2[1] - t1[1]
            t3 = (t2[0] - dy, t2[1] + dx)
            t4 = (t1[0] - dy, t1[1] + dx)
            if t3 in trees and t4 in trees:
                total_squares += 1
                if dy == 0:
                    grid_squares += 1

    return grid_squares, total_squares


def main() -> None:
    with open("day03.txt") as f:
        rows = f.read()

    grid_squares, total_squares = count_squares(rows)
    print("grid aligned & rotated squares:", (grid_squares, total_squares))


if __name__ == "__main__":
    main()
