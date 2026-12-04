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
        all_combos = product(unique_instructions, repeat=instruction_length)
        for instructions in all_combos:
            new_barcode = produce_barcode(instructions, len(barcode))
            m = re.match(barcode, new_barcode)
            if m:
                return "".join(instructions)
    return ""


def get_shortest_length(barcode: str) -> int:

    for ptn_len in range(6, len(barcode)):
        for shift in range(ptn_len):
            colors = set(barcode[shift::ptn_len])
            colors.discard("?")
            if len(colors) > 1:
                break
        else:
            return ptn_len
    return 0


def main():

    instructions_length = 0
    with open("day04.txt") as f:
        for line in f:
            barcode = line.strip()
            instruction = get_instructions(barcode)
            instructions_length += len(instruction)

    print(f"total instrucntion length for all barcodes: {instructions_length}")

    with open("day04.txt") as f:
        lines = [line.strip() for line in f]
        barcode = "".join(lines)
        print(
            f"instruction length for a merged single barcode: {get_shortest_length(barcode)=}"
        )


def asserts():
    assert len(get_instructions("???")) == 1
    assert len(get_instructions("??b?????")) == 1
    assert len(get_instructions("?rv")) == 2
    assert len(get_instructions("rgbrgbrgbr")) == 3
    assert len(get_instructions("??bg?v??")) == 4
    assert len(get_instructions("o??v???y")) == 5


if __name__ == "__main__":
    main()
