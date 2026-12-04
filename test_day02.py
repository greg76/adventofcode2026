from pathlib import Path

from day02 import get_distance, ptn_reverse, reorder_prg

assert ptn_reverse == "rvbgyo"

assert get_distance("roygbv") == 11
assert get_distance("vbgyor") == 30
assert get_distance("vvvvvv") == 35

assert reorder_prg("vrvbvg") == "rvvvbg"
assert get_distance(reorder_prg("vrvbvg")) == 33
assert get_distance(reorder_prg("groovyyoyo")) == 55
assert get_distance(reorder_prg("roygbvroygbvroygbv")) == 103

input_path = Path(__file__).with_name("day02.txt")
if input_path.is_file():
    prg = input_path.read_text().strip()
    assert get_distance(prg) == 3930
    assert get_distance(reorder_prg(prg)) == 6433
