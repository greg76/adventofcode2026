# https://adventofcode.com/2026/day/5

from collections import deque
from pathlib import Path

PRESSES = 3
MAX_DISPLAY_VALUE = 9999


def apply_button(value: int, button: str) -> int:
    if button[0] == "/":
        number = int(button[1:])
        return value // number
    elif button[0] == "*":
        number = int(button[1:])
        return value * number
    elif "->" in button:
        members = button.split("->")
        new_str = str(value).replace(members[0], members[1])
        return int(new_str)
    elif button == "oct":
        new_str = oct(value)[2:]
        return int(new_str)
    elif button == "bksp":
        return value // 10
    else:
        return value * 10 + int(button)


def get_values_for_presses(buttons: list[str], press_count: int) -> set[int]:
    values = {0}
    for _ in range(press_count):
        values = {apply_button(value, button) for value in values for button in buttons}
    return values


def get_all_values(buttons: list[str]) -> set[int]:
    visited = {0}
    queue = deque([0])

    while queue:
        current = queue.popleft()
        for button in buttons:
            result = apply_button(current, button)
            if result <= MAX_DISPLAY_VALUE and result not in visited:
                visited.add(result)
                queue.append(result)

    return visited


def main():
    input_path = Path(__file__).with_name("day05.txt")
    buttons = [button.strip("[] ") for button in input_path.read_text().strip().split()]
    print(f"buttons({len(buttons)}): {', '.join(buttons)}")

    total = sum(get_values_for_presses(buttons, PRESSES))
    print(f"sum after {PRESSES} presses= {total}")

    sum_of_all_values = sum(get_all_values(buttons))
    print(f"{sum_of_all_values= }")


if __name__ == "__main__":
    main()
