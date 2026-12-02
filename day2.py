from collections import Counter

import utils

# 012345
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv

# tests
# roygbv = 11


def part1():
    test_inputs = ["roygbv", "vbgyor", "vvvvvv"]
    inpt = utils.listify_str(utils.get_input(2))

    cur_char = "r"
    dist = 0
    for i in list(inpt[0]):
        # for i in list(test_inputs[2]):
        dist += dist_to_color(cur_char, i)
        cur_char = i
    print(dist)


def part2():
    test_inputs = ["vrvbvg"]
    inpt = utils.listify_str(utils.get_input(2))
    counts = Counter(inpt[0])

    total_dist = 0
    curr_char = "r"
    for i in list(inpt[0]):
        # for i in list(test_inputs[0]):
        next_char, dist = most_dist(curr_char, counts)
        curr_char = next_char
        total_dist += dist
        counts[next_char] -= 1
    print(total_dist)


def most_dist(curr_char: str, counts: dict) -> str:
    print(counts)
    max_char = ""
    max_dist = 0
    for char in counts:
        if counts[char] > 0:
            dist = dist_to_color(curr_char, char)
            if dist > max_dist:
                max_dist = dist
                max_char = char
    print(max_char, max_dist)
    return max_char, max_dist


def dist_to_color(start: str, end: str) -> int:
    # roygbv
    # 012345
    color_map = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    dist = (color_map[end] - color_map[start]) % 6
    if dist == 0:
        dist = 6
    # print(f"{start} -> {end} = {dist}")
    return dist


if __name__ == "__main__":
    # part1()
    part2()
