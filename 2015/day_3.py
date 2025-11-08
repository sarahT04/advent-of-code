# P1: count houses that receive at least one present
# P2: Robo santa
from utils import get_puzzle_list

DIRECTION = {
    '>': 1,
    '<': -1,
    '^': 1j,
    'v': -1j
}

def main() -> tuple[int, int, int]:
    santa_coordinate = 0 + 0j
    robo_coordinate = 0 + 0j
    
    santa_house_coordinate = set()
    santa_house_coordinate.add(santa_coordinate)
    
    robo_house_coordinate = set()
    robo_house_coordinate.add(robo_coordinate)
    
    for i, char in enumerate(get_puzzle_list()):
        move_coordinate = DIRECTION.get(char, 0)
        if (i % 2):
            santa_coordinate += move_coordinate
            santa_house_coordinate.add(santa_coordinate)
        else:
            robo_coordinate += move_coordinate 
            robo_house_coordinate.add(robo_coordinate)
    
    total_unique = len(santa_house_coordinate | robo_house_coordinate)
    return len(santa_house_coordinate), len(robo_house_coordinate), total_unique

    
if __name__ == "__main__":
    print(main())