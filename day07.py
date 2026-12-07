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


Ref = At | Offset | Between
Graph = dict[str, list[Ref]]


def parse_line(line: str) -> tuple[str, Ref]:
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


def resolve(graph: Graph, name: str) -> tuple[int, int]:
    match graph[name][-1]:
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
    graph: Graph = {}
    for line in input_path.read_text().splitlines():
        if line.strip():
            name, ref = parse_line(line)
            graph.setdefault(name, []).append(ref)

    print(f"SHOVEL @ {resolve(graph, 'SHOVEL')}")


if __name__ == "__main__":
    main()
