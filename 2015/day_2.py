# P1: calculate the required wrapping paper for each gift
# P2: calculate the required ribbon for each gift

import sys, os
# Add parent folder of 'advent_of_code' to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_list

def calculate_surface_area(a: int, b: int, c:int) -> int:
    return 2*a*b + 2*b*c + 2*c*a

def calculate_smallest_side_area(a: int, b: int, c:int) -> int:
    return min(a*b, b*c, c*a)

def calculate_shortest_distance_on_sides(a: int, b: int) -> int:
    return 2*a + 2*b

def calculate_volume(a: int, b: int, c:int) -> int:
    return a*b*c

def p1() -> tuple[int, int]:
    wrapping_paper_feet = 0
    
    for puzzle in get_puzzle_list():
        a, b, c = sorted(map(int, puzzle.split('x')))
        wrapping_paper_feet += calculate_surface_area(a=a, b=b, c=c)
        wrapping_paper_feet += calculate_smallest_side_area(a=a, b=b, c=c)
        
    return (wrapping_paper_feet)

def p2() -> tuple[int, int]:
    wrapping_paper_feet = 0
    ribbon_feet = 0
    
    for puzzle in get_puzzle_list():
        a, b, c = sorted(map(int, puzzle.split('x')))
        wrapping_paper_feet += calculate_surface_area(a=a, b=b, c=c)
        wrapping_paper_feet += calculate_smallest_side_area(a=a, b=b, c=c)
        ribbon_feet += calculate_shortest_distance_on_sides(a=a, b=b)
        ribbon_feet += calculate_volume(a=a, b=b, c=c)
        
    return (wrapping_paper_feet, ribbon_feet)

if __name__ == "__main__":
    print(p1())
    print(p2())