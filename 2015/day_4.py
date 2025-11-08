# To do this, he needs to find MD5 hashes which, in hexadecimal, 
# start with at least five (p1) and six (p2) zeroes.

import hashlib
from utils import get_puzzle_string

def main() -> int:
    i = 1
    while True:
        candidate_string = f"{get_puzzle_string()}{i:06}"
        res = hashlib.md5(candidate_string.encode()).hexdigest()
        if (res[:6] == "000000"):
            return i
        i += 1
    return 0

if __name__ == "__main__":
    print(main())
    