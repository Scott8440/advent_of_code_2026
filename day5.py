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
        if current == 0:
            new = int(m[0])
        else: 
            new = int(str(current)+m[0])
    elif m := mult_re.fullmatch(button):
        new = current*int(m[1])
    elif m := div_re.fullmatch(button):
        new = current// int(m[1])
    elif m := rep_re.fullmatch(button):
        new = int(str(current).replace(str(m[1]), str(m[2])))
    elif button == "oct":
        new = int(oct(current)[2:])
    elif button == "bksp":
        new_str = str(current)[:len(str(current))-1]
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
    while True:
        current_num_seen = len(seen)
        for val in list(seen):
            for but in buttons:
                new = apply_button(val, but, limit=4)
                log.debug(f"{val} -> {but} -> {new}")
                seen.add(new)
        log.debug(seen)
        if len(seen) == current_num_seen:
            break
    return sum(seen) 

parse = utils.listify_str

if __name__ == "__main__":
    utils.run()
