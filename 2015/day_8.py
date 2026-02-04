import sys, os
# Add parent folder of 'advent_of_code' to sys.path so I can use get_puzzle helper.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_list

def translate_hexadecimal(hex_string: str) -> str:
    # translate it to 2 hexadecimal characters
    # PS: \x\xabo happens
    hex_pair = hex_string[0:2]
    if hex_pair == "\\x":
        return translate_hexadecimal(hex_string[2:])
    integer_value = int(hex_pair, 16)
    character = chr(integer_value)
    return character    

def sanitize_string(string: str, p2: bool):
    """
    If p2 is False: decode the in-code string to its in-memory representation.
    If p2 is True: return the newly encoded code representation (including surrounding quotes).
    """
    if p2:
        # Encode the entire original code representation (including its existing quotes)
        out = ['"']
        for ch in string:
            if ch == '"':
                out.append('\\"')
            elif ch == '\\':
                out.append('\\\\')
            else:
                out.append(ch)
        out.append('"')
        return "".join(out)

    # Decode path: remove surrounding quotes if present
    memory_string = string
    if memory_string.startswith('"') and memory_string.endswith('"') and len(memory_string) >= 2:
        memory_string = memory_string[1:-1]

    new_memory_string = []
    i = 0
    n = len(memory_string)

    while i < n:
        char = memory_string[i]
        if char == "\\":
            # trailing backslash -> literal
            if i + 1 >= n:
                new_memory_string.append("\\")
                i += 1
                continue
            nxt = memory_string[i + 1]
            if nxt == "\\":
                new_memory_string.append("\\")
                i += 2
            elif nxt == '"':
                new_memory_string.append('"')
                i += 2
            elif nxt == "x":
                hex_digits = memory_string[i + 2:i + 4]
                if len(hex_digits) == 2:
                    new_memory_string.append(translate_hexadecimal(hex_digits))
                    i += 4
                else:
                    # malformed \x — skip the escape
                    i += 2
            else:
                # unknown escape — keep the next char
                new_memory_string.append(nxt)
                i += 2
        else:
            new_memory_string.append(char)
            i += 1

    return "".join(new_memory_string)

def main(p2: bool = False):
    string_code_sum = 0
    string_memory_sum = 0
    for string in get_puzzle_list():
        string_code_sum += len(string)
        string_memory_sum += len(sanitize_string(string, p2))
    
    return string_code_sum - string_memory_sum
        

if __name__ == "__main__":
    # print(main())
    print(main(True))