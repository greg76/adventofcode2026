# https://adventofcode.com/2026/day/8


def generate_password(seed: str, start: int, length: int) -> str:
    password = seed
    n = 0
    while len(password) < start + length:
        password += password[n : n + n + 1][::-1]
        n += 1

    return password[start - 1 : start + length - 1]


def main():
    test_pwd = generate_password("abcde", 60, 8)
    print(test_pwd)
    assert test_pwd == "dceacbed"

    pwd = generate_password("krdhjtcf", 1589, 16)
    print(pwd)
    assert pwd == "dctjhkfcdrjhdctj"


if __name__ == "__main__":
    main()
