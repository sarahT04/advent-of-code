import re
import sys
import os
# Add parent folder of 'advent_of_code' to sys.path so I can use get_puzzle helper.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_list

MY_AUNT_SUE = {
        "children": 3,
        "cats": 7,
        "samoyeds": 2,
        "pomeranians": 3,
        "akitas": 0,
        "vizslas": 0,
        "goldfish": 5,
        "trees": 3,
        "cars": 2,
        "perfumes": 1
    }


def parse_string(string: str) -> str:
    pattern = re.compile(r"Sue (\d+): (.+)")

    sue_id, attrs = pattern.match(string).groups()
    values = dict(re.findall(r"(\w+): (\d+)", attrs))

    return (int(sue_id), {k: int(v) for k, v in values.items()})

def p1():
    my_sue_id = 0
    sue_resemblance_points = 0
    for sues in get_puzzle_list():
        sue_points = 0
        sue_id, sue_value = parse_string(sues)
        sue_keys = sue_value.keys()
        for sue_key in sue_keys:
            if sue_key in MY_AUNT_SUE and sue_value[sue_key] == MY_AUNT_SUE[sue_key]:
                sue_points += 1
            sue_points += len(MY_AUNT_SUE.keys())
        if sue_points > sue_resemblance_points:
            sue_resemblance_points = sue_points
            my_sue_id = sue_id
    
    return my_sue_id


def p2():
    my_sue_id = 0
    sue_resemblance_points = 0
    for sues in get_puzzle_list():
        sue_points = 0
        sue_id, sue_value = parse_string(sues)
        sue_keys = sue_value.keys()
        for sue_key in sue_keys:
            if sue_key in MY_AUNT_SUE:
                # the cats and trees readings indicates that there are greater than that many 
                if sue_key == "cats" or sue_key == "trees":
                    my_sue_value = MY_AUNT_SUE[sue_key]
                    possible_sue_value = sue_value[sue_key]
                    if possible_sue_value > my_sue_value :
                        sue_points += 1
                elif sue_key == "pomeranians" or sue_key == "goldfish":
                    my_sue_value = MY_AUNT_SUE[sue_key]
                    possible_sue_value = sue_value[sue_key]
                    if possible_sue_value < my_sue_value:
                        sue_points += 1
                else:
                    if sue_value[sue_key] == MY_AUNT_SUE[sue_key]:
                        sue_points += 1
            sue_points += len(MY_AUNT_SUE.keys())
        if sue_points > sue_resemblance_points:
            sue_resemblance_points = sue_points
            my_sue_id = sue_id
    
    return my_sue_id


if __name__ == "__main__":
    # print(p1())
    print(p2())
