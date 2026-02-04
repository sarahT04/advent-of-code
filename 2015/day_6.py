import numpy as np
from typing import Tuple
import sys, os
# Add parent folder of 'advent_of_code' to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_list

INSTRUCTIONS = (
    "turnon",
    "turnoff",
    "toggle"
)

GRID_SIZE = 1000 # (1000 x 1000) = 1 mil

def parse_string(string: str) -> Tuple[str, Tuple[int, int], Tuple[int, int]]:
    """Parse an instruction like 'turnon 489,959 through 759,964'.
    Returns (command, (x1,y1), (x2,y2)) where command is normalized to
    'turnon', 'turnoff' or 'toggle'."""
    
    _string = string.split(" through" )
    second_range = list(map(int, _string[1].split(",")))
    command, first_range = _string[0].split(" ")
    return command, list(map(int, first_range.split(","))), second_range

def p2() -> int:
    grid = np.zeros((GRID_SIZE, GRID_SIZE))
    for string in get_puzzle_list():
        command, (x1, y1), (x2, y2) = parse_string(string)
        # numpy uses row,y first then col,x
        rows = slice(y1, y2 + 1)
        cols = slice(x1, x2 + 1)

        if command == "turnon":
            grid[rows, cols] += 1
        elif command == "turnoff":
            grid[rows, cols] = np.maximum(0, grid[rows, cols] -1)
        else:  # "toggle"
            grid[rows, cols] += 2

    return int(grid.sum())

def p1() -> int:
    grid = np.zeros((GRID_SIZE, GRID_SIZE), dtype=bool)
    for string in get_puzzle_list():
        command, (x1, y1), (x2, y2) = parse_string(string)
        # numpy uses row,y first then col,x
        rows = slice(y1, y2 + 1)
        cols = slice(x1, x2 + 1)

        if command == "turnon":
            grid[rows, cols] = True
        elif command == "turnoff":
            grid[rows, cols] = False
        else:  # "toggle"
            grid[rows, cols] ^= True  # in-place toggle

    return int(grid.sum())
    
if __name__ == "__main__":
    # print(p1())
    print(p2())