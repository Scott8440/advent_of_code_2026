import utils
from utils import log

DAY = 3

"""
.#.# inpt(0, 1), inpt[0][3]
....
.#.# inpt[2][1], inpt[2][3]
"""


def check_hash(inpt: list[list[str]], i, j) -> bool:
    if i < 0 or j < 0:
        return False
    if i >= len(inpt) or j >= len(inpt[i]):
        return False
    return inpt[i][j] == "#"


def part1(inpt: list[list[str]]) -> int:
    log.debug(inpt)

    squares = 0
    for i_start in range(len(inpt[0])):
        for j_start in range(len(inpt)):
            if not check_hash(inpt, i_start, j_start):
                continue
            # log.debug(f"**Found check at [{i_start}][{j_start}]**")
            for j in range(j_start + 1, len(inpt[0])):
                if check_hash(inpt, i_start, j):
                    # log.debug(f"check at ({i_start},{j})")
                    # log.debug(f"DIST = {j-j_start}")
                    dist = j - j_start
                    if (
                        check_hash(inpt, i_start + dist, j_start)
                        and check_hash(inpt, i_start, j_start + dist)
                        and check_hash(inpt, i_start + dist, j_start + dist)
                    ):
                        # log.debug(f"SQUARE FROM ({i_start},{j_start}) of dist {dist}")
                        squares += 1
                    continue
    return squares


def get_rotated_corners(i1, j1, i2, j2) -> list[tuple(int, int)]:
    # assume i2 >= i1, j2 >= j1
    diff_i = i2 - i1
    diff_j = j2 - j1

    # if diff_j > 0 and diff_i == 0, this is a normal square
    # if both > 0, this is a rotated square
    #  continue the rotation around by flipping signs and adding
    # (0,1) -> (1,4) -> dist = (1,3)
    # (0,1), (1,4),(4,3),(3,0)
    # from start:
    #  1. (0,1)+(+1, +3)   (1,4)
    #  2. (1,4)+(+3,-1)    (4,3)
    #  3. (4,3)+(-1,-3)    (3,0)
    c2 = (i1 + diff_i, j1 + diff_j)
    c3 = (c2[0] + diff_j, c2[1] - diff_i)
    c4 = (c3[0] - diff_i, c3[1] - diff_j)
    return [c3, c4]


def has_square(inpt, i1, j1) -> bool:
    # check all i,j that are greater or equal
    for i in range(i1, len(inpt)):
        for j in range(j1 + 1, len(inpt[i])):
            if not check_hash(inpt, i, j):
                continue
            # if (i1, j1) == (i, j):
            #     continue
            log.debug(f"Checking ({i1},{j1}),({i},{j}) for corners")
            corners = get_rotated_corners(i1, j1, i, j)
            log.debug(corners)
            if check_hash(inpt, corners[0][0], corners[0][1]) and check_hash(
                inpt, corners[1][0], corners[1][1]
            ):
                log.debug("  has square true")
                return True
    return False


def part2(inpt: list[list[str]]) -> int:
    squares = 0
    log.debug("PART 2")
    for i_start in range(len(inpt[0])):
        for j_start in range(len(inpt)):
            if not check_hash(inpt, i_start, j_start):
                continue
            log.debug(f"Checking {i_start},{j_start} for square")
            if has_square(inpt, i_start, j_start):
                squares += 1
    return squares


parse = utils.listify_str_lists

if __name__ == "__main__":
    utils.run()
