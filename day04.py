# https://adventofcode.com/2026/day/4

import re
from itertools import product


def produce_barcode(instructions, length: int) -> str:
    core = "".join(instructions)
    repeat = length // len(instructions) + 1
    return (core * repeat)[:length]


def get_instructions(barcode: str) -> str:
    barcode = barcode.replace("?", ".")
    detected_instructions = barcode.replace(".", "")
    unique_instructions = set(detected_instructions)
    if len(unique_instructions) == 0:
        return "r"
    if len(unique_instructions) == 1:
        return unique_instructions.pop()
    for instruction_length in range(2, len(barcode) + 1):
        for instructions in product(unique_instructions, repeat=instruction_length):
            new_barcode = produce_barcode(instructions, len(barcode))
            m = re.match(barcode, new_barcode)
            if m:
                return "".join(instructions)
    return ""


def main():

    instructions_length = 0
    with open("day04.txt") as f:
        for line in f:
            barcode = line.strip()
            instruction = get_instructions(barcode)
            if len(instruction) == 0:
                print(barcode)
            instructions_length += len(instruction)

    print(f"{instructions_length}")


def asserts():
    assert len(get_instructions("???")) == 1
    assert len(get_instructions("??b?????")) == 1
    assert len(get_instructions("?rv")) == 2
    assert len(get_instructions("rgbrgbrgbr")) == 3
    assert len(get_instructions("??bg?v??")) == 4
    assert len(get_instructions("o??v???y")) == 5


if __name__ == "__main__":
    main()
