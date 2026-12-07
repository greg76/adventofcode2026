# https://adventofcode.com/2026/day/6

from collections import defaultdict, deque
from math import isqrt
from pathlib import Path

Graph = dict[int, set[int]]


def get_distances(graph: Graph, from_id: int) -> dict[int, int]:
    distances = {from_id: 0}
    queue = deque([from_id])

    while queue:
        node = queue.popleft()
        for neighbour in graph[node]:
            if neighbour not in distances:
                distances[neighbour] = distances[node] + 1
                queue.append(neighbour)

    return distances


def build_graph(graph_str: str) -> Graph:
    graph = defaultdict(set)  # creates empty set when accessing a missing key
    for line in graph_str.splitlines():
        from_str, neighbours_str = line.split("-")
        from_id = int(from_str)
        for to_str in neighbours_str.split(","):
            to_id = int(to_str)
            graph[from_id].add(to_id)
            graph[to_id].add(from_id)
    return dict(graph)


def find_middle(graph: Graph) -> int:
    first_corner, *other_corners = (
        node for node, neighbours in graph.items() if len(neighbours) == 2
    )
    distances_from_first = get_distances(graph, first_corner)
    adjacent_corner = min(other_corners, key=distances_from_first.__getitem__)
    distances_from_adjacent = get_distances(graph, adjacent_corner)

    width = isqrt(len(graph))
    # The center is width - 1 steps from each of these adjacent corners.
    # (true for a n*n grid graph)
    distance_to_middle = width - 1

    middle_id = next(
        node
        for node in graph
        if distances_from_first[node]
        == distances_from_adjacent[node]
        == distance_to_middle
    )

    return middle_id


def main() -> None:
    input_path = Path(__file__).with_name("day06.txt")
    graph = build_graph(input_path.read_text().strip())
    middle = find_middle(graph)
    print(f"{middle=}")


if __name__ == "__main__":
    main()
