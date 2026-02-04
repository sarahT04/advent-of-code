# To do this, he needs to find MD5 hashes which, in hexadecimal, 
# start with at least five (p1) and six (p2) zeroes.

import hashlib
import sys, os
# Add parent folder of 'advent_of_code' to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_string

def p1() -> int:
    count = 5
    i = 1
    while True:
        candidate_string = f"{get_puzzle_string()}{i:05}"
        res = hashlib.md5(candidate_string.encode()).hexdigest()
        if res.startswith("0" * count):
            return i
        i += 1

def p2() -> int:
    count = 6
    i = 1
    while True:
        candidate_string = f"{get_puzzle_string()}{i:06}"
        res = hashlib.md5(candidate_string.encode()).hexdigest()
        if res.startswith("0" * count):
            return i
        i += 1

if __name__ == "__main__":
    print(p1())
    print(p2())
    