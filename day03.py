# https://adventofcode.com/2026/day/3

import re


def parse_rows(rows: str) -> list[tuple[int, int]]:
    map = [line.strip() for line in rows.strip().splitlines()]
    coords = [
        (m.start(), y) for y, line in enumerate(map) for m in re.finditer("#", line)
    ]
    return coords


# grid aligned squares
def count_aligned_squares(map_str: str) -> int:
    map = map_str.strip().splitlines()
    squares = 0
    height = len(map)

    for y1, line in enumerate(map):
        tree_positions = [m.start() for m in re.finditer("#", line)]
        for i, x1 in enumerate(tree_positions[:-1]):
            for x2 in tree_positions[i + 1 :]:
                distance = x2 - x1
                y2 = y1 + distance
                if y2 < height and map[y2][x1] == "#" and map[y2][x2] == "#":
                    squares += 1
    return squares


with open("day03.txt") as f:
    map = f.read()

squares = count_aligned_squares(map)
print("grid aligned squares:", squares)

assert squares == 322
assert (
    count_aligned_squares("""
#.###
.##.#
##.##
.#.#.
.##.#
""")
    == 1
)
assert (
    count_aligned_squares("""
.##..
.##.#
.....
#.##.
..##.
""")
    == 2
)
assert (
    count_aligned_squares("""
#####
#####
#####
#####
#####
""")
    == 30
)


# rotated squares
def count_rotated_squares(rows: str) -> int:
    tree_coords = parse_rows(rows)
    trees = set(tree_coords)
    squares = 0

    for i, t1 in enumerate(tree_coords[:-1]):
        for t2 in tree_coords[i + 1 :]:
            if t2[0] > t1[0]:
                dx = t2[0] - t1[0]
                dy = t2[1] - t1[1]
                t3 = (t2[0] - dy, t2[1] + dx)
                t4 = (t1[0] - dy, t1[1] + dx)
                if t3 in trees and t4 in trees:
                    squares += 1
    return squares


squares = count_rotated_squares(map)
print("rotated squares:", squares)
assert squares == 1281

assert (
    count_rotated_squares("""
        #######
        #######
        #######
        #######
        #######
        #######
        #######
""")
    == 196
)

assert (
    count_rotated_squares("""
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
""")
    == 5
)
