import utils
from utils import log
import re
import z3


DAY = 7

at_re = re.compile(r"(\w+) is at (\d+),(\d+)")
is_re = re.compile(r"(\w+) is ([-+]\d+),([-+]\d+) from (\w+)")
between_re = re.compile(r"(\w+) is between (\w+) and (\w+)")

class CoordEntry:
    name: str
    r: int
    c: int

    def __init__(self, name: str, r: int, c: int):
        self.name = name
        self.r = r
        self.c = c

def part1(inpt: list[int]) -> int:
    num_clues = len(inpt)
    cords: dict[tuple[int, int]] = {}
    is_entries: list[tuple[str, str, int, int]] = []
    between_entries: list[tuple[str, str, str]] = []
    # log.debug(inpt)
    for line in inpt:
        if m := at_re.fullmatch(line):
            # log.debug(m[1])
            # log.debug(int(m[2]))
            # log.debug(int(m[3]))
            cords[m[1]] = (int(m[2]), int(m[3]))
            continue
        elif m := is_re.fullmatch(line):
            is_entries.append((m[1], m[4], int(m[2]), int(m[3])))
            # log.debug(m)
        elif m := between_re.fullmatch(line):
            between_entries.append((m[1], m[2], m[3]))
            # log.debug(m)
        else:
            raise ValueError("none matched")
    

    shovel_found = False
    x_found = False
    count = 0
    print("Starting...")
    while not "SHOVEL" in cords:
        # go through each is_entry if from is in cords, add 
        print(f"Num `is` entries: {len(is_entries)}")
        for idx, i in enumerate(is_entries):
            if i[1] in cords and not i[0] in cords:
                frm = cords[i[1]]
                cords[i[0]] = (frm[0]+i[2], frm[1]+i[3])
                count += 1
                del is_entries[idx]
            elif i[0] in cords and not i[1]:
                frm = cords[i[0]]
                cords[i[1]] = (frm[0]-i[2], frm[1]-i[3])
                count += 1
                del is_entries[idx]
        print(f"Num `between` entries: {len(between_entries)}")
        for idx, i in enumerate(between_entries):
            """A is between B and C"""
            """ b  -  a  -  c"""
            a = i[0]
            b = i[1]
            c = i[2]
            if b in cords and c in cords and not a in cords:
                crdB = cords[b]
                crdC = cords[c]
                cords[i[0]] = ((crdB[0]+crdC[0])//2, (crdB[1]+crdC[1])//2)
                count += 1
                del between_entries[idx]
            elif a in cords and c in cords and not b in cords:
                log.debug("A and C, not B")
                diffX = cords[c][0] - cords[a][0]
                diffY = cords[c][1] - cords[a][1]
                cords[b] = (cords[a][0] - diffX, cords[a][1] - diffY)
                log.debug(f"{cords[b]} <- new")
                log.debug(cords[a])
                log.debug(cords[c])
                count += 1
                del between_entries[idx]
            elif a in cords and b in cords and not c in cords:
                log.debug("A and B, not C")
                diffX = cords[a][0] - cords[b][0]
                diffY = cords[a][1] - cords[b][1]
                cords[c] = (cords[a][0] + diffX, cords[a][1] + diffY)
                log.debug(cords[b])
                log.debug(cords[a])
                log.debug(f"{cords[c]} <- new")
                count += 1
                del between_entries[idx]

        if i[0] == "SHOVEL":
            shovel_found = True
        if i[0] == "X":
            x_found = True
            continue
        if count == 0:
            raise RuntimeError("stalled")
        print(f"Total Cords: {len(cords)} / {num_clues}")
        # print(count)
        count = 0
    return f"{cords["SHOVEL"][0]},{cords["SHOVEL"][1]}"


def part2(inpt: list[int]) -> int:
    s = z3.Solver()
    P = lambda S: z3.Reals(f"{S}_x {S}_y")
    for instruction in inpt:
        match instruction.split():
            case [a, "is", "at", xy]:
                s.add(*(p == int(v) for p, v in zip(P(a), xy.split(","))))
            case [a, "is", d, "from", b]:
                s.add(*(p == q + int(v) for p, q, v in zip(P(a), P(b), d.split(","))))
            case [a, "is", "between", b, "and", c]:
                s.add(*(2 * p == q + r for p, q, r in zip(P(a), P(b), P(c))))
            case _:
                assert False

    assert s.check() == z3.sat
    m = s.model()
    return ",".join(m[v].as_string() for v in P("X"))

parse = utils.lists_of_strs

if __name__ == "__main__":
    utils.run()
