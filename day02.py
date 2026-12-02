# https://adventofcode.com/2026/day/2

from collections import Counter

ptn = "roygbv"
ptn_len = len(ptn)

with open("day02.txt") as f:
    prg = f.read().strip()


def get_distance(prg: str) -> int:
    distance = 0
    for cmd in prg:
        pos = ptn.find(cmd)
        sub_pos = distance % ptn_len
        if pos > sub_pos:
            distance += pos - sub_pos
        else:
            distance += ptn_len + pos - sub_pos
    return distance

# Keep the starting waypoint and reverse the order of commands
# in the new program compared to original pattern to make the
# distances longer when a new type of waypoint is selected.

ptn_reverse = ptn[0] + ptn[:0:-1]
assert ptn_reverse == "rvbgyo"


def reorder_prg(prg: str) -> str:
    counts = Counter(prg)
    reordered_prg = "".join(cmd * counts[cmd] for cmd in ptn_reverse)
    return reordered_prg


assert get_distance("roygbv") == 11
assert get_distance("vbgyor") == 30
assert get_distance("vvvvvv") == 35

print(f"{get_distance(prg)=}")
assert get_distance(prg) == 3930

assert reorder_prg("vrvbvg") == "rvvvbg"
assert get_distance(reorder_prg("vrvbvg")) == 33
assert get_distance(reorder_prg("groovyyoyo")) == 55
assert get_distance(reorder_prg("roygbvroygbvroygbv")) == 103

print(f"{get_distance(reorder_prg(prg))=}")
assert get_distance(reorder_prg(prg)) == 6433
