from day05 import get_value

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

for example in examples:
    result_str, button_str = example.split(":")
    buttons = parse_buttons(button_str)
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
