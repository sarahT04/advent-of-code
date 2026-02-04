import sys, os
# Add parent folder of 'advent_of_code' to sys.path so I can use get_puzzle helper.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_string
import re
import json

def sum_numbers(obj):
    if isinstance(obj, int):
        return obj
    elif isinstance(obj, list):
        return sum(sum_numbers(item) for item in obj)
    elif isinstance(obj, dict):
        if "red" in obj.values():
            return 0
        return sum(sum_numbers(value) for value in obj.values())
    else:
        return 0

def p1() -> int:
    string = get_puzzle_string()
    # Use regex to find all numbers (including negative)
    numbers = re.findall(r'-?\d+', string)
    return sum(int(num) for num in numbers)

def p2():
    d = {}
    with open("./input/input_12.txt", "r") as f:
        d = json.load(f)
    return sum_numbers(d)
            
    
if __name__ == "__main__":
    # print(p1())
    print(p2())