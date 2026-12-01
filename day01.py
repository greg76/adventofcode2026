# https://adventofcode.com/2026/day/1

from collections import Counter
from math import prod

with open("day01.txt") as f:
    counts = Counter(map(int, f))

ordered = sorted(counts, key=counts.__getitem__, reverse=True)

top = ordered[:3]
bottom = ordered[-3:]

print(f"{top=} {prod(top)=}")
print(f"{bottom=} {prod(bottom)=}")
