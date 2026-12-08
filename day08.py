# https://adventofcode.com/2026/day/8


def generate_password(seed: str, start: int, length: int) -> str:
    start_index = start - 1
    end_index = start_index + length
    password = seed
    n = 0
    while len(password) < end_index:
        password += password[n : 2 * n + 1][::-1]
        n += 1

    return password[start_index:end_index]


def main() -> None:
    print(f"{(test_pwd := generate_password('abcde', 60, 8)) = }")
    assert test_pwd == "dceacbed"

    print(f"{(pwd := generate_password("krdhjtcf", 1589, 16)) = }")
    assert pwd == "dctjhkfcdrjhdctj"


if __name__ == "__main__":
    main()
