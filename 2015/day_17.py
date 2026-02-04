import sys, os
# Add parent folder of 'advent_of_code' to sys.path so I can use get_puzzle helper.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_list
from itertools import combinations

def p1():
    EGGNOG = 150
    ns = list(map(int, get_puzzle_list()))
    count = 0
    for i in range(1, len(ns)):
        for n in combinations(ns, i):
            if sum(n) == EGGNOG:
                count += 1
    return count
    
def p2():
    EGGNOG = 150
    ns = list(map(int, get_puzzle_list()))
    count = 0
    for i in range(1, len(ns)):
        subtotal = 0
        for n in combinations(ns, i):
            if sum(n) == EGGNOG:
                count += 1
                subtotal += 1
        if subtotal:
            print(f"Combinations: {i}, subtotal: {subtotal}")
    return count

if __name__ == "__main__":
    # print(p1())
    print(p2())