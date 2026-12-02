import utils
from utils import log


def part1(inpt) -> int:
    counts = {}
    for val in inpt:
        if val in counts:
            counts[val] += 1
        else:
            counts[val] = 1

    top3 = [(0, 0), (0, 0), (0, 0)]
    for val in counts:
        count = counts[val]
        if count > top3[0][1]:
            top3[2] = top3[1]
            top3[1] = top3[0]
            top3[0] = (val, count)
            continue
        if count > top3[1][1]:
            top3[2] = top3[1]
            top3[1] = (val, count)
            continue
        if count > top3[2][1]:
            top3[2] = (val, count)

    log.debug(top3)
    return top3[0][0] * top3[1][0] * top3[2][0]


def part2(inpt) -> int:
    counts = {}
    for val in inpt:
        if val in counts:
            counts[val] += 1
        else:
            counts[val] = 1
    min3 = [(0, len(inpt)), (0, len(inpt)), (0, len(inpt))]
    for val in counts:
        count = counts[val]
        if count < min3[0][1]:
            min3[2] = min3[1]
            min3[1] = min3[0]
            min3[0] = (val, count)
            continue
        if count < min3[1][1]:
            min3[2] = min3[1]
            min3[1] = (val, count)
            continue
        if count < min3[2][1]:
            min3[2] = (val, count)

    log.debug(min3)
    return min3[0][0] * min3[1][0] * min3[2][0]


parse = utils.listify_int

if __name__ == "__main__":
    # inpt = utils.listify_int(utils.get_input(1))
    # print(f"Part 1: {part1(inpt)}")
    # print(f"Part 2: {part2(inpt)}")
    utils.run()
