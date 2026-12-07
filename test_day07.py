from day07 import At, Between, Offset, parse_line, resolve

example = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""".strip()

graph = {name: [ref] for name, ref in map(parse_line, example.splitlines())}
assert graph == {
    "A": [At(10606, 13707)],
    "B": [Offset("A", 17, -161)],
    "C": [Offset("D", -91, 60)],
    "E": [At(10379, 13888)],
    "G": [Offset("H", 0, 0)],
    "SHOVEL": [Between("F", "C")],
    "F": [At(9960, 13817)],
    "D": [Between("E", "B")],
}

assert resolve(graph, "A") == (10606, 13707)
assert resolve(graph, "B") == (10623, 13546)
assert resolve(graph, "D") == (10501, 13717)
assert resolve(graph, "C") == (10410, 13777)
assert resolve(graph, "SHOVEL") == (10185, 13797)

print("ok.")
