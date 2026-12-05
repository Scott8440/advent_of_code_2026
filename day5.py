import utils
from utils import log
import re

DAY = 5

buttons = ["oct", "*7", "4", "0->3", "9", "*6", "1->9", "/3", "bksp"]
test_buttons = ["9", "*9", "/2", "1->9", "oct", "bksp"]

num_re = re.compile(r"\d")
mult_re = re.compile(r"\*(\d)")
div_re = re.compile(r"\/(\d)")
rep_re = re.compile(r"(\d)->(\d)")

def apply_button(current: int, button: str, limit: int = None) -> int:
    new = 0
    if m := num_re.fullmatch(button):
        new = current*10+int(m[0])
    elif m := mult_re.fullmatch(button):
        new = current*int(m[1])
    elif m := div_re.fullmatch(button):
        new = current// int(m[1])
    elif m := rep_re.fullmatch(button):
        new = int(str(current).replace(str(m[1]), str(m[2])))
    elif button == "oct":
        new = int(oct(current)[2:])
    elif button == "bksp":
        new_str = str(current)[:-1]
        if not new_str:
            new = 0
        else: new = int(new_str)
    if limit and len(str(new)) > limit:
        return current
    return new



def part1(inpt: list[int]) -> int:
    seen = set([0])

    num_presses = 0
    while num_presses < 3:
        for val in list(seen):
            for but in buttons:
                new = apply_button(val, but)
                log.debug(f"{val} -> {but} -> {new}")
                seen.add(new)
        log.debug(seen)
        num_presses += 1
    return sum(seen) 

def part2(inpt: list[int]) -> int:
    seen = set([0])
    frontier = set([0])
    while True:
        new_to_check = list(frontier)
        frontier = set()
        for val in new_to_check:
            for but in buttons:
                new = apply_button(val, but, limit=5)
                log.debug(f"{val} -> {but} -> {new}")
                frontier.add(new)
        log.debug(frontier)
        if not frontier - seen:
            break
        seen.update(frontier)
    return sum(seen) 

# old implementation
def part2_old(inpt: list[int]) -> int:
    seen = set([0])
    while True:
        num_current_seen = len(seen)
        for val in list(seen):
            for but in buttons:
                new = apply_button(val, but, limit=5)
                log.debug(f"{val} -> {but} -> {new}")
                seen.add(new)
        log.debug(seen)
        if num_current_seen == len(seen):
            break
    return sum(seen) 

parse = utils.listify_str

if __name__ == "__main__":
    utils.run()
