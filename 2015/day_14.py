import sys, os
# Add parent folder of 'advent_of_code' to sys.path so I can use get_puzzle helper.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.utils import get_puzzle_list

def parse_string(string: str) -> dict:
    name, _ = string.split(" can fly ")
    speed, _ = _.split(" km/s for ")
    duration, _ = _.split(" seconds, but then must rest for ")
    rest, _ = _.split(" ")
    return (name, int(speed), int(duration), int(rest))

def calculate_distance(speed, duration, rest, seconds_traveled):
    cycles = duration + rest
    completed_cycles = seconds_traveled // cycles
    distance = completed_cycles * duration * speed
    
    remaining_time = seconds_traveled % cycles
    # if the remaining time is higher than duration, it means that it is currently in break time
    distance += min(duration, remaining_time) * speed
    
    return distance

def p1():
    SECONDS_TRAVELED = 2503
    names = list(map(parse_string, get_puzzle_list()))
    return max(calculate_distance(speed, duration, rest, SECONDS_TRAVELED) for name, speed, duration, rest in names)

def p2():
    # sadly we gotta do it manually
    SECONDS_TRAVELED = 2503
    points_scoreboard = []
    for name, speed, duration, rest in map(parse_string, get_puzzle_list()):
        points_scoreboard.append({
            "name": name, "speed": speed,
            "duration": duration, "rest": rest,
            "dist": 0, "points": 0,
            "racing": True, "duration_left": duration, "rest_left": 0
        })

    for t in range(1, SECONDS_TRAVELED + 1):
        # update state and distance
        for n in points_scoreboard:
            if n["racing"]:
                n["dist"] += n["speed"]
                n["duration_left"] -= 1
                if n["duration_left"] == 0:
                    n["racing"] = False
                    n["rest_left"] = n["rest"]
            else:
                n["rest_left"] -= 1
                if n["rest_left"] == 0:
                    n["racing"] = True
                    n["duration_left"] = n["duration"]

        # award points to all leaders (ties included)
        lead = max(n["dist"] for n in points_scoreboard)
        for n in points_scoreboard:
            if n["dist"] == lead:
                n["points"] += 1

    return max(n["points"] for n in points_scoreboard)

if __name__ == "__main__":
    # print(p1())
    print(p2())