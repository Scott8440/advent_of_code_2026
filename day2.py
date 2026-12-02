from collections import Counter

import utils
from utils import log

# 012345
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv


def part1(inpt):
    cur_char = "r"
    dist = 0
    for i in list(inpt[0]):
        dist += dist_to_color(cur_char, i)
        cur_char = i
    return dist


def part2(inpt):
    counts = Counter(inpt[0])

    total_dist = 0
    curr_char = "r"
    for i in list(inpt[0]):
        next_char, dist = most_dist(curr_char, counts)
        curr_char = next_char
        total_dist += dist
        counts[next_char] -= 1
    return total_dist


def most_dist(curr_char: str, counts: dict) -> str:
    max_char = ""
    max_dist = 0
    for char in counts:
        if counts[char] > 0:
            dist = dist_to_color(curr_char, char)
            if dist > max_dist:
                max_dist = dist
                max_char = char
    return max_char, max_dist


def dist_to_color(start: str, end: str) -> int:
    # roygbv
    # 012345
    color_map = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    dist = (color_map[end] - color_map[start]) % 6
    if dist == 0:
        dist = 6
    log.debug(f"{start} -> {end} = {dist}")
    return dist


parse = utils.listify_str
if __name__ == "__main__":
    # inpt = utils.listify_str(utils.get_input(2))
    # print(f"Part 1: {part1(inpt)}")
    # print(f"Part 2: {part2(inpt)}")
    utils.run()
