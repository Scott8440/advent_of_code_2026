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


def search(buttons: list[str], screen_limit: int = None, max_presses: int = None):
    seen = set([0])
    frontier = set([0])
    num_presses = 0
    while True:
        if max_presses and num_presses >= max_presses:
            break
        new_to_check = list(frontier)
        for val in new_to_check:
            for but in buttons:
                new = apply_button(val, but, limit=screen_limit)
                log.debug(f"{val} -> {but} -> {new}")
                frontier.add(new)
        frontier = frontier - seen
        log.debug(frontier)
        if not frontier:
            break
        seen.update(frontier)
        num_presses += 1
    return sum(seen) 


def part1(inpt: list[int]) -> int:
    return search(buttons, max_presses = 3) 

def part2(inpt: list[int]) -> int:
    return search(buttons, screen_limit=4) 

parse = utils.listify_str

if __name__ == "__main__":
    utils.run()
