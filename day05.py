# https://adventofcode.com/2026/day/5

from itertools import product
from pathlib import Path


def get_value(buttons: tuple[str, ...]) -> int:
    value = 0
    for button in buttons:
        if button[0] == "/":
            number = int(button[1:])
            value = value // number
        elif button[0] == "*":
            number = int(button[1:])
            value = value * number
        elif "->" in button:
            members = button.split("->")
            new_str = str(value).replace(members[0], members[1])
            value = int(new_str)
        elif button == "oct":
            new_str = oct(value)[2:]
            value = int(new_str)
        elif button == "bksp":
            value = value // 10
        else:
            try:
                number = int(button)
            except ValueError:
                print(f"Not supported button type: {button}")
            else:
                value = number if value == 0 else value * 10 + number
    return value


def main():
    input_path = Path(__file__).with_name("day05.txt")
    buttons = [button.strip("[] ") for button in input_path.read_text().strip().split()]
    print("buttons: ", ", ".join(buttons))
    combos = list(product(buttons, repeat=3))
    print(f"{len(buttons)=} {len(combos)=}")

    unique_results = {get_value(combo) for combo in combos}
    total = sum(unique_results)
    print(f"{total=}")


if __name__ == "__main__":
    main()
