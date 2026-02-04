import sys, os
# Add parent folder of 'advent_of_code' to sys.path so I can use get_puzzle helper.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_list

"""
def allocations(names, total):
    A, B, C, D = names  # example with 4
    for xA in range(total + 1):
        for xB in range(total - xA + 1):
            for xC in range(total - xA - xB + 1):
                xD = total - xA - xB - xC
                yield {A: xA, B: xB, C: xC, D: xD}
"""

def allocations(names, total):
    # General N-way allocation via backtracking: integers >= 0 that sum to total
    def backtrack(i, remaining, cur):
        if i == len(names) - 1:
            cur[names[i]] = remaining
            yield cur.copy()
            return
        for x in range(remaining + 1):
            cur[names[i]] = x
            yield from backtrack(i + 1, remaining - x, cur)
    yield from backtrack(0, total, {})

def parse_string(string: str, p1: bool = True) -> str:
    name, _ = string.split(": ")
    menu = {name: {}}
    ingredients = _.split(", ")
    for ingredient in ingredients:
        key, val = ingredient.split(" ")
        menu[name][key] = int(val)
    return menu

def p1():
    TEASPOONS = 100
    menu = {}
    for cake in get_puzzle_list():
        menu.update(parse_string(cake))
    cake_names = list(menu.keys())
    best_val = {}
    best_score = 0
    for val in allocations(cake_names, TEASPOONS):
        cake_score = 0
        # Sum attributes across all ingredients
        capacity   = sum(menu[cake_name]["capacity"]   * teaspoon for cake_name, teaspoon in val.items())
        durability = sum(menu[cake_name]["durability"] * teaspoon for cake_name, teaspoon in val.items())
        flavor     = sum(menu[cake_name]["flavor"]     * teaspoon for cake_name, teaspoon in val.items())
        texture    = sum(menu[cake_name]["texture"]    * teaspoon for cake_name, teaspoon in val.items())
            
        cake_score += max(0, capacity) * max(0, durability) * max(0, flavor) * max(0, texture)
        
        if cake_score > best_score:
            best_val = val
            best_score = cake_score
            
    return best_val, best_score

def p2():
    TEASPOONS = 100
    menu = {}
    for cake in get_puzzle_list():
        menu.update(parse_string(cake))
    cake_names = list(menu.keys())
    best_val = {}
    best_score = 0
    for val in allocations(cake_names, TEASPOONS):
        cake_score = 0
        # Sum attributes across all ingredients
        capacity   = sum(menu[cake_name]["capacity"]   * teaspoon for cake_name, teaspoon in val.items())
        durability = sum(menu[cake_name]["durability"] * teaspoon for cake_name, teaspoon in val.items())
        flavor     = sum(menu[cake_name]["flavor"]     * teaspoon for cake_name, teaspoon in val.items())
        texture    = sum(menu[cake_name]["texture"]    * teaspoon for cake_name, teaspoon in val.items())
        calories   = sum(menu[cake_name]["calories"]   * teaspoon for cake_name, teaspoon in val.items())
        
        if calories == 500:
            cake_score += max(0, capacity) * max(0, durability) * max(0, flavor) * max(0, texture)
        else: continue
        
        if cake_score > best_score:
            best_val = val
            best_score = cake_score
            
    return best_val, best_score


if __name__ == "__main__":
    # print(p1())
    print(p2())