# P1: An opening parenthesis, (, means he should go up one floor, and a closing parenthesis, ), means he should go down one floor.
# P2: find the position of the first character that causes him to enter the basement (floor -1)

import sys, os
# Add parent folder of 'advent_of_code' to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_string

UP_CHAR = '('
DOWN_CHAR = ')'
UP_AMOUNT = 1
DOWN_AMOUNT = -1

BASEMENT_COUNT = -1

def p1():
    count = 0
    basement_count = 0
    for char in get_puzzle_string():
        if (char == UP_CHAR):
            count += UP_AMOUNT
            continue
        elif (char == DOWN_CHAR):
            count += DOWN_AMOUNT
            continue
    return (count, basement_count)


def p2():
    count = 0
    basement_count = 0
    for i, char in enumerate(get_puzzle_string()):
        if (basement_count == 0 and count == BASEMENT_COUNT):
            basement_count = i
        if (char == UP_CHAR):
            count += UP_AMOUNT
            continue
        elif (char == DOWN_CHAR):
            count += DOWN_AMOUNT
            continue
    return (count, basement_count)
    
if __name__ == "__main__":
    print(p1())
    # print(p2())