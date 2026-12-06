import utils
from utils import log

DAY = 6

"""
facts: 
* corner nodes have exactly 2 connections
* anything else has 4
* 
"""

class Connection:
    node: int
    conns: list[int]

    def __init__(self, left, conns):
        self.node = left
        self.conns =  conns

def from_str(inpt: str):
    left = int(inpt[:inpt.find("-")])
    conns = [int(y) for y in inpt[inpt.find("-")+1:].split(",")]
    return Connection(left, conns)


def make_connections(inpt: list[Connection]) -> dict[int, list[int]]:
    ret = {}
    for conn in inpt:
        pass

def part1(inpt: list[str]) -> int:
    log.debug(inpt)
    conns = list[Connection]
    for i in inpt:
        conns.append(from_str(i))
    print(conns)
    pass


def part2(inpt: list[str]) -> int:
    pass

parse = utils.listify_str

if __name__ == "__main__":
    utils.run()
