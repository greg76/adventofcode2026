# https://adventofcode.com/2026/day/6

from collections import deque
from math import isqrt


def get_distances(from_id: int) -> dict:
    distances = {from_id: 0}
    queue = deque([from_id])

    while queue:
        v = queue.popleft()
        for u in graph[v]:
            if u not in distances:
                distances[u] = distances[v] + 1
                queue.append(u)

    return distances


sample = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

# lines = sample.strip().splitlines()
# print(lines)

with open("input.txt") as f:
    lines = f.read().strip().splitlines()

graph = {}
for line in lines:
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

corners = [node for node, edges in graph.items() if len(edges) == 2]
print(f"{corners=}")

d1 = get_distances(corners[0])
corner_dists = {corner: d1[corner] for corner in corners}
neighbour_corner = sorted(corner_dists.items(), key=lambda item: item[1])[1][0]

d2 = get_distances(neighbour_corner)

width = isqrt(len(graph))

middle = next(node for node in graph if d1[node] == d2[node] == width - 1)

print(f"{middle=}")
