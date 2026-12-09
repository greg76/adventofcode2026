from day09 import print_duration, resolve

example = """
...#..
......
F...F.
L..7..
......
...#..
"""
assert print_duration(resolve(example)) == 290_521

tiny_example = """
F-7
|#|
L-J
"""
assert print_duration(resolve(tiny_example)) == 50_104

large_example = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""
assert print_duration(resolve(large_example)) == 1_853_455

print("ok.")
