import utils
from utils import log

DAY = 4


def min_instructions(code: str) -> int:
    """
    length 1:
      * letter -> letter (1)
      * ? -> anything    (1)
    length 2:
      * oo -> o   (1)
      * ov -> ov  (2)
      * ?o -> o   (1)
      * o? -> o   (1)
    length 3:
      * o(2) ->

    o ->    (o)
    o? ->   (o)
    o?? ->  (o)
    o??v -> (ov)
    o??v??? -> (ov)
    o??v???y -> ovyvo

    facts:
    min() >= len(distinct_letters(code))

    * start with num_distinct.
    * compute modulo position of each character
    * if each distinct position has unfilled character this is the minimum
        * Otherwise there will be a collision - increase by 1 try again
        * ?only use chars available to start out with?
    """

    split = set(code.replace("?", ""))
    min_insts = max(len(split), 1)
    while min_insts <= len(code):
        if attempt_min(min_insts, code):
            break
        min_insts += 1
    return min_insts


def attempt_min(num_insts: int, code: str) -> bool:
    # log.debug(f"--- Attempting with {num_insts} ---")
    attempt = {}
    split = set(code.replace("?", ""))
    for idx, c in enumerate(code):
        mod_idx = idx % num_insts
        if mod_idx in attempt:
            if attempt[mod_idx] != c and attempt[mod_idx] != "?" and c != "?":
                return False
            if attempt[mod_idx] == "?":
                attempt[mod_idx] = c
        else:
            attempt[mod_idx] = c
    return True


def part1(inpt: list[str]) -> int:
    log.debug(inpt)
    total_instructions = 0
    for barcode in inpt:
        total_instructions += min_instructions(barcode)
    return total_instructions


def part2(inpt: list[str]) -> int:
    return min_instructions("".join(inpt))


parse = utils.listify_str

if __name__ == "__main__":
    utils.run()
