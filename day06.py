# https://adventofcode.com/2026/day/6

from collections import deque
from math import isqrt
from pathlib import Path


def get_distances(graph: dict, from_id: int) -> dict:
    distances = {from_id: 0}
    queue = deque([from_id])

    while queue:
        v = queue.popleft()
        for u in graph[v]:
            if u not in distances:
                distances[u] = distances[v] + 1
                queue.append(u)

    return distances


def build_graph(graph_str: str) -> dict:
    graph = {}
    for line in graph_str.splitlines():
        from_str, to_str = line.split("-")
        from_id = int(from_str)
        to_ids = {int(to_node) for to_node in to_str.split(",")}
        if from_id in graph:
            graph[from_id].update(to_ids)
        else:
            graph[from_id] = to_ids
        for to_id in to_ids:
            if to_id in graph:
                graph[to_id].add(from_id)
            else:
                graph[to_id] = {from_id}
    return graph


def find_middle(graph: dict) -> int:
    corners = [node for node, edges in graph.items() if len(edges) == 2]

    d1 = get_distances(graph, corners[0])
    corner_dists = {corner: d1[corner] for corner in corners}
    neighbour_corner = sorted(corner_dists.items(), key=lambda item: item[1])[1][0]

    d2 = get_distances(graph, neighbour_corner)

    width = isqrt(len(graph))

    return next(node for node in graph if d1[node] == d2[node] == width - 1)


def main():
    input_path = Path(__file__).with_name("day06.txt")
    graph = build_graph(input_path.read_text().strip())
    middle = find_middle(graph)
    print(f"{middle=}")


if __name__ == "__main__":
    main()
