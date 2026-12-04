# https://adventofcode.com/2026/day/1

from collections import Counter
from collections.abc import Iterable
from math import prod


def top_and_bottom(numbers: Iterable[int]) -> tuple[list[int], list[int]]:
    counts = Counter(numbers)
    ordered = sorted(counts, key=counts.__getitem__, reverse=True)
    return ordered[:3], ordered[-3:]


def main() -> None:
    with open("day01.txt") as f:
        top, bottom = top_and_bottom(map(int, f))

    print(f"{top=} {prod(top)=}")
    print(f"{bottom=} {prod(bottom)=}")


if __name__ == "__main__":
    main()
