from collections import Counter

ptn = "roygbv"
ptn_len = len(ptn)

with open("day02.txt") as f:
    prg = f.read().strip()


def get_distance(prg: str | list) -> int:
    distance = 0
    for cmd in prg:
        pos = ptn.find(cmd)
        sub_pos = distance % ptn_len
        if pos > sub_pos:
            distance += pos - sub_pos
        else:
            distance += ptn_len + pos - sub_pos
    return distance


print(f"{get_distance(prg)=}")
assert get_distance(prg) == 3930

counts = Counter(prg)
print(f"{counts=}")

ptn_ord = "rvgyo"

new_prg = ""
for cmd in ptn_ord:
    new_prg += cmd * counts[cmd]

print(f"{get_distance(new_prg)}")
assert get_distance(new_prg) == 6433
