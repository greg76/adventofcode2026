from pathlib import Path

from day01 import top_and_bottom

numbers = [4, 2, 1, 3, 2, 1, 3, 2, 1, 1]
assert top_and_bottom(numbers) == ([1, 2, 3], [2, 3, 4])

input_path = Path(__file__).with_name("day01.txt")
if input_path.is_file():
    with input_path.open() as f:
        top, bottom = top_and_bottom(map(int, f))
    assert (top, bottom) == ([278, 773, 392], [692, 933, 602])
