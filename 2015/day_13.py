from itertools import permutations
import sys
import os
# Add parent folder of 'advent_of_code' to sys.path so I can use get_puzzle helper.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_list

def get_route_length(graph, path):
    total = 0
    n = len(path)
    for i in range(n):
        a = path[i]
        b = path[(i + 1) % n]  # right neigbour of circle
        if a == "me" or b == "me": # if me is sitting, no value is given
            continue
        total += graph[a][b] + graph[b][a]
    return total

def parse_string(name: str) -> str:
    first_name, _ = name.split(" would ")
    _, next_name = _.split(" happiness units by sitting next to ")
    arg, amount = _.split(" ")
    return (first_name, next_name.rstrip('.'), int(amount) if arg == "gain" else -int(amount))

def build_graph():
    parsed_names = {}
    for name in get_puzzle_list():
        frm, to, weight = parse_string(name)
        parsed_names.setdefault(frm, {})[to] = weight
    return parsed_names

def p1():
    graph = build_graph()
    names = list(graph.keys())
    # For a circular arrangement, you should fix one person to avoid duplicate rotations.
    fixed = names.pop(0)
    best = max(get_route_length(graph, [fixed] + list(perm)) for perm in permutations(names))
    return best

def p2():
    graph = build_graph()
    names = list(graph.keys())
    names += ["me"]
    fixed = names.pop(0)
    best = max(get_route_length(graph, [fixed] + list(perm)) for perm in permutations(names))
    return best

if __name__ == "__main__":
    # print(p1())
    print(p2())
