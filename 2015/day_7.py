import sys, os
# Add parent folder of 'advent_of_code' to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_list

rshift = lambda x, y: x >> y
lshift = lambda x, y: x << y
andc = lambda x, y: x & y
orc = lambda x, y: x | y

BITWISE_COMMANDS = {
    "RSHIFT": rshift,
    "LSHIFT": lshift,
    "AND": andc,
    "OR": orc
}

P1_TOKEN = "a"
P2_TOKEN = "b"

def parse_string(string: str):
    """Parse an instruction like 'x LSHIFT 2 -> f'.
    Returns (CIRCUIT TYPES, (parsed_string))"""
    
    left, right = string.split(" -> ")
    target = right.strip()
    parts = left.split()
    if len(parts) == 1: # 19138 -> b
        return target, ("ASSIGN", parts[0])
    if len(parts) == 2 and parts[0] == "NOT": # NOT fx -> fy
        return target, ("NOT", parts[1])
    # ea AND eb -> ed
    a, op, b = parts
    return target, (op, a, b)

def main(p2: bool = False):
    data_table = {}
    if p2:
        data_table = { 'b': 16076 }
    puzzle = get_puzzle_list()
    
    def get_value(token: str):
        if token.isdigit():
            return int(token)
        return data_table.get(token)
    
    # build instruction table
    instr = {}
    for string in puzzle:
        target, entry = parse_string(string)
        instr[target] = entry
    # make a shallow copy because we are going pop the items to create the data_table
    unresolved = dict(instr)
    while unresolved:
        for target, entry in list(unresolved.items()):
            op = entry[0]
            if op == "ASSIGN":
                if p2 and target == P2_TOKEN:
                    if target in unresolved:
                        unresolved.pop(target)
                    continue
                val = get_value(entry[1])
                if val is None:
                    continue
                data_table[target] = val & 0xFFFF
        
            elif op == "NOT":
                val = get_value(entry[1])
                if val is None:
                    continue
                data_table[target] = (~val) & 0xFFFF
            
            else: 
                val_1 = get_value(entry[1])
                val_2 = get_value(entry[2])
                if val_1 is None or val_2 is None:
                    continue
                func = BITWISE_COMMANDS.get(op)
                data_table[target] = func(val_1, val_2) & 0xFFFF  
            
            unresolved.pop(target)
    
    if P1_TOKEN in data_table:
        return data_table[P1_TOKEN]
    
    print("Not found")
            
if __name__ == "__main__":
    # print(main())
    print(main(p2=True))