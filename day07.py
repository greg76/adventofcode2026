# https://adventofcode.com/2026/day/7

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class At:
    x: int
    y: int


@dataclass(frozen=True)
class Offset:
    reference: str
    dx: int
    dy: int


@dataclass(frozen=True)
class Between:
    first: str
    second: str


def parse_line(line: str) -> tuple[str, At | Offset | Between]:
    line = line.strip()
    if match := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)", line):
        name, x, y = match.groups()
        return name, At(int(x), int(y))

    if match := re.fullmatch(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line):
        name, dx, dy, reference = match.groups()
        return name, Offset(reference, int(dx), int(dy))

    if match := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
        name, first, second = match.groups()
        return name, Between(first, second)

    raise ValueError(f"Invalid map line: {line!r}")


def resolve(graph: dict[str, At | Offset | Between], name: str) -> tuple[int, int]:
    match graph[name]:
        case At(x, y):
            return x, y
        case Offset(reference, dx, dy):
            x, y = resolve(graph, reference)
            return x + dx, y + dy
        case Between(first, second):
            first_x, first_y = resolve(graph, first)
            second_x, second_y = resolve(graph, second)
            return (first_x + second_x) // 2, (first_y + second_y) // 2


def main() -> None:
    input_path = Path(__file__).with_name("day07.txt")
    graph = dict(
        parse_line(line) for line in input_path.read_text().splitlines() if line.strip()
    )

    print(f"SHOVEL @ {resolve(graph, 'SHOVEL')}")

    # print(f"X @ {resolve(graph, 'X')}") this breaks due to broken references


if __name__ == "__main__":
    main()
