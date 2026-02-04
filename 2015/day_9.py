import sys, os
# Add parent folder of 'advent_of_code' to sys.path so I can use get_puzzle helper.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_list
from itertools import permutations

def parse_string(string):
    left, weight = string.split(" = ")
    frm, to = left.split(" to ")
    
    return frm, to, int(weight)

def build_graph():
    destination_map = {}
    for string in get_puzzle_list():
        frm, to, weight = parse_string(string)
        destination_map.setdefault(frm, {})[to] = weight
        destination_map.setdefault(to, {})[frm] = weight
    
    return destination_map

def get_route_length(graph, path):
    return sum(graph[path[i]][path[i+1]] for i in range(len(path)-1))

# He can start and end at any two (different) locations he wants, 
# but he must visit each location exactly once. What is the shortest 
# distance he can travel to achieve this?
def p1():
    destination_map = build_graph()
    departure_cities = list(destination_map.keys())
    best = min(get_route_length(destination_map, perm) for perm in permutations(departure_cities))
    return best

def p2():
    destination_map = build_graph()
    departure_cities = list(destination_map.keys())
    worst = max(get_route_length(destination_map, perm) for perm in permutations(departure_cities))
    return worst

if __name__ == "__main__":
    # print(p1())
    print(p2())