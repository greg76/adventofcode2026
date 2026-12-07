from pathlib import Path

from day06 import build_graph, find_middle, get_distances

# The example grid from the puzzle page.
example = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip()

example_graph = build_graph(example)
assert get_distances(example_graph, 6) == {
    6: 0,
    1: 1,
    5: 1,
    8: 1,
    9: 1,
    2: 2,
    3: 2,
    4: 2,
    7: 2,
}
assert find_middle(example_graph) == 6

input_path = Path(__file__).with_name("day06.txt")
assert find_middle(build_graph(input_path.read_text().strip())) == 1142

print("ok.")
