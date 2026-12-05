# https://adventofcode.com/2026/day/5

from collections import deque
from itertools import product
from pathlib import Path


def apply_button(value: int, button: str) -> int:
    new_value = 0
    if button[0] == "/":
        number = int(button[1:])
        new_value = value // number
    elif button[0] == "*":
        number = int(button[1:])
        new_value = value * number
    elif "->" in button:
        members = button.split("->")
        new_str = str(value).replace(members[0], members[1])
        new_value = int(new_str)
    elif button == "oct":
        new_str = oct(value)[2:]
        new_value = int(new_str)
    elif button == "bksp":
        new_value = value // 10
    else:
        try:
            number = int(button)
        except ValueError:
            print(f"Not supported button type: {button}")
        else:
            new_value = number if value == 0 else value * 10 + number
    return new_value


def get_value(buttons: tuple[str, ...]) -> int:
    value = 0
    for button in buttons:
        value = apply_button(value, button)
    return value

def get_all_values(buttons: list[str]) -> set:
    visited = {0}
    queue = deque([0])

    while queue:
        current = queue.popleft()
        for button in buttons:
            result = apply_button(current, button)
            if result > 9999:
                continue
            if result not in visited:
                visited.add(result)
                queue.append(result)

    return visited


def main():
    input_path = Path(__file__).with_name("day05.txt")
    buttons = [button.strip("[] ") for button in input_path.read_text().strip().split()]
    print("buttons: ", ", ".join(buttons))
    combos = list(product(buttons, repeat=3))
    print(f"{len(buttons)=} {len(combos)=}")

    unique_results = {get_value(combo) for combo in combos}
    total = sum(unique_results)
    print(f"{total=}")

    sum_of_all_values = sum(get_all_values(buttons))
    print(f"{sum_of_all_values=}")


if __name__ == "__main__":
    main()
