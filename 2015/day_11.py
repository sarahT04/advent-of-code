import sys
import os
# Add parent folder of 'advent_of_code' to sys.path so I can use get_puzzle helper.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_string

def is_three_letters_increasing(password: str) -> bool:
    """
    Passwords must include one increasing straight of at least three letters, like abc, bcd, cde, and so on, up to xyz
    """
    return any(
        ord(a) + 1 == ord(b) and ord(a) + 2 == ord(c)
        for a, b, c in zip(password, password[1:], password[2:])
    )


def is_legal_double(password: str) -> bool:
    """
    Passwords must contain at least two different, non-overlapping pairs of letters, like aa, bb, or zz.
    """
    pairs = []
    for a, b in zip(password, password[1:]):
        if a == b and a not in pairs:
            pairs += [a]
    return len(pairs) >= 2


def is_legal(password: str) -> bool:
    """
    Passwords may not contain the letters i, o, or l
    """
    return not any(l in password for l in ['i', 'o', 'l'])


def is_good_password(password: str) -> bool:
    return is_legal(password) and is_legal_double(password) and is_three_letters_increasing(password)


def increment_string(password: list[str]) -> list[str]:
    if not password:
        return ["a"]
    password[-1] = "a" if ord(password[-1]) + \
        1 > ord("z") else chr(ord(password[-1]) + 1)
    return password if password[-1] != "a" else increment_string(password[:-1]) + ["a"]


def p1() -> str:
    password = list(get_puzzle_string())
    new_password = increment_string(password)
    while not is_good_password(new_password):
        new_password = increment_string(new_password)
    return "".join(new_password)


def p2(password: str) -> str:
    new_password = increment_string(password)
    while not is_good_password(new_password):
        new_password = increment_string(new_password)
    return "".join(new_password)


if __name__ == "__main__":
    p1 = list(p1())
    print(p2(p1))
