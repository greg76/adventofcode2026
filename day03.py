# https://adventofcode.com/2026/day/3

import re


def parse_rows(rows: str) -> list[tuple[int, int]]:
    map = [line.strip() for line in rows.strip().splitlines()]
    coords = [
        (m.start(), y) for y, line in enumerate(map) for m in re.finditer("#", line)
    ]
    return coords

def count_squares(rows: str) -> tuple[int, int]:
    tree_coords = parse_rows(rows)
    trees = set(tree_coords)
    rotated_squares = grid_squares = 0

    for i, t1 in enumerate(tree_coords[:-1]):
        for t2 in tree_coords[i + 1 :]:
            if t2[0] > t1[0]:
                dx = t2[0] - t1[0]
                dy = t2[1] - t1[1]
                t3 = (t2[0] - dy, t2[1] + dx)
                t4 = (t1[0] - dy, t1[1] + dx)
                if t3 in trees and t4 in trees:
                    rotated_squares += 1
                    if dy == 0:
                        grid_squares += 1

    return grid_squares, rotated_squares


with open("day03.txt") as f:
    map = f.read()

squares = count_squares(map)
print("grid aligned & rotated squares:", squares)

# Checks to see if future optimisation would break the results.

assert squares == (322, 1281)

assert count_squares("""
    #######
    #######
    #######
    #######
    #######
    #######
    #######
""") == (91, 196)

assert count_squares("""
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#
""") == (1, 5)

assert count_squares("""
    .##..
    .##.#
    .....
    #.##.
    ..##.
""") == (2, 3)

assert count_squares("""
    #####
    #####
    #####
    #####
    #####
""") == (30, 50)
