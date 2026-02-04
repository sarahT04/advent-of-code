import sys, os
# Add parent folder of 'advent_of_code' to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_list

"""
Now, a nice string is one with all of the following properties:

It contains a pair of any two letters that appears at least twice in the string without overlapping, like xyxy (xy) or aabcdefgaa (aa), but not like aaa (aa, but it overlaps).
It contains at least one letter which repeats with exactly one letter between them, like xyx, abcdefeghi (efe), or even aaa.
"""
def p2() -> int:
    nice_string_count = 0
    
    for string in get_puzzle_list():
        letters_paired = False
        repeating_between_count = False
        count = set()
        for a, b in zip(string, string[2:]):
            if a == b:
                repeating_between_count = True
                break
            
        for i, (a, b) in enumerate(zip(string, string[1:])):
            val = f"{a}{b}"
            if (val in count):
                if (string[i-1] == a):
                    continue
                letters_paired = True
                break
            
            count.add(val)
        
        if letters_paired and repeating_between_count:
            nice_string_count += 1
    
    return nice_string_count


"""
A nice string is one with all of the following properties:

It contains at least three vowels (aeiou only), like aei, xazegov, or aeiouaeiouaeiou.
It contains at least one letter that appears twice in a row, like xx, abcdde (dd), or aabbccdd (aa, bb, cc, or dd).
It does not contain the strings ab, cd, pq, or xy, even if they are part of one of the other requirements.

"""
def p1() -> int:
    forbidden_string = {"ab", "cd", "pq", "xy"}
    vowels = set("aeiou")
    nice_string_count = 0
    
    for string in get_puzzle_list():
        if any(f in string for f in forbidden_string):
            continue
        
        vowel_count = 0
        has_double = False
        # sliding window mechanism
        for a, b in zip(string, string[1:]):
            if a == b:
                has_double = True
            if a in vowels: 
                vowel_count += 1
        
        # zip skips last char so we have to take account for it
        if string[-1] in vowels:
            vowel_count += 1
        
        if vowel_count >= 3 and has_double:
            nice_string_count += 1
            
    return nice_string_count
        

if __name__ == "__main__":
    print(p2())