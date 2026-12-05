from itertools import product
from pathlib import Path

from day05 import get_all_values, get_value

examples = """
1: [9][oct][bksp]
2: [9][/2][/2]
4: [9][/2]
5: [9][oct][/2]
8: [9][*9][bksp]
9: [9]
11: [9][oct]
13: [9][oct][oct]
36: [9][/2][*9]
40: [9][*9][/2]
49: [9][9][/2]
81: [9][*9]
89: [9][*9][1->9]
99: [9][9]
119: [9][oct][9]
121: [9][*9][oct]
143: [9][9][oct]
729: [9][*9][*9]
819: [9][*9][9]
891: [9][9][*9]
999: [9][9][9]
""".strip().splitlines()


def parse_buttons(button_list: str) -> tuple[str, ...]:
    return tuple(tag.strip("[] ") for tag in button_list.split("]["))


total = 0
example_buttons: set[str] = set()

for example in examples:
    result_str, button_str = example.split(":")
    buttons = parse_buttons(button_str)
    example_buttons.update(buttons)
    print(result_str, button_str, buttons)
    value = get_value(buttons)
    try:
        assert value == int(result_str)
    except AssertionError:
        print(example, get_value(parse_buttons(button_str)))
    else:
        total += value

print(f"{total=}")
assert total == 4268
assert sum(get_all_values(sorted(example_buttons))) == 35332647

input_path = Path(__file__).with_name("day05.txt")
if input_path.is_file():
    input_buttons = [button.strip("[] ") for button in input_path.read_text().split()]
    assert (
        sum({get_value(combo) for combo in product(input_buttons, repeat=3)}) == 18827
    )
    assert sum(get_all_values(input_buttons)) == 40752998
