# P1: count houses that receive at least one present
# P2: Robo santa
import sys
import os
# Add parent folder of 'advent_of_code' to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_string

DIRECTION = {
    '>': 1,
    '<': -1,
    '^': 1j,
    'v': -1j
}

def p1():
    santa_coordinate = 0 + 0j

    santa_house_coordinate = set()
    santa_house_coordinate.add(santa_coordinate)

    for char in get_puzzle_string():
        move_coordinate = DIRECTION.get(char, 0)
        santa_coordinate += move_coordinate
        santa_house_coordinate.add(santa_coordinate)

    total_unique = len(santa_house_coordinate)
    return total_unique

def p2() -> tuple[int, int, int]:
    santa_coordinate = 0 + 0j
    robo_coordinate = 0 + 0j

    santa_house_coordinate = set()
    santa_house_coordinate.add(santa_coordinate)

    robo_house_coordinate = set()
    robo_house_coordinate.add(robo_coordinate)

    for i, char in enumerate(get_puzzle_string()):
        move_coordinate = DIRECTION.get(char, 0)
        if (i % 2) == 0:
            santa_coordinate += move_coordinate
            santa_house_coordinate.add(santa_coordinate)
        else:
            robo_coordinate += move_coordinate
            robo_house_coordinate.add(robo_coordinate)

    total_unique = len(santa_house_coordinate | robo_house_coordinate)
    return total_unique

if __name__ == "__main__":
    print(p1())
    # print(p2())
