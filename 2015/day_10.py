import sys, os
# Add parent folder of 'advent_of_code' to sys.path so I can use get_puzzle helper.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_string

def get_output(string) -> str:
    count = 1
    output = ""
    curr = string[0]
    for i in range(1, len(string)):
        if string[i] == curr:
            count += 1
        else:
            output += f"{count}{curr}"
            count = 1
            curr = string[i]
    output += f"{count}{curr}"
    return output

def p1():
    APPLY = 40
    string = get_puzzle_string()
    for i in range(APPLY):
        string = get_output(string)
    return len(string)

def p2():
    APPLY = 50
    string = get_puzzle_string()
    for i in range(APPLY):
        string = get_output(string)
    return len(string)

if __name__ == "__main__":
    # print(p1())
    print(p2())