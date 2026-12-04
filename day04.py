# https://adventofcode.com/2026/day/4

from pathlib import Path


def get_shortest_length(barcode: str) -> int:
    for pattern_length in range(1, len(barcode) + 1):
        for offset in range(pattern_length):
            colors = set(barcode[offset::pattern_length])
            colors.discard("?")
            if len(colors) > 1:
                break
        else:
            return pattern_length
    return 0


def main() -> None:
    input_path = Path(__file__).with_name("day04.txt")
    barcodes = [line.strip() for line in input_path.read_text().splitlines()]

    total_length = sum(map(get_shortest_length, barcodes))
    merged_length = get_shortest_length("".join(barcodes))

    print(f"Total instruction length for all barcodes: {total_length}")
    print(f"Instruction length for the merged barcode: {merged_length}")


if __name__ == "__main__":
    main()
