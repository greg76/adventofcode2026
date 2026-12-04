from pathlib import Path

from day03 import count_squares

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

input_path = Path(__file__).with_name("day03.txt")
if input_path.is_file():
    assert count_squares(input_path.read_text()) == (322, 1281)
