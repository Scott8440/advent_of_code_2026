import utils
from utils import log
import math

DAY = 6

"""
facts: 
* corner nodes have exactly 2 connections
* edge has exactly 3
* anything else has 4
* grid is a square
* middle node should have equal num of connections to edge in each direction
"""

class Grid:
    nodes: dict[int, set[int]]

    def __init__(self, nodes: dict[int, set[int]]):
        self.nodes = nodes

    def print(self):
        for left in sorted(self.nodes.keys()):
            print(f"{left}: {sorted(self.nodes[left])}")

class Connection:
    node: int
    conns: list[int]

    def __init__(self, left, conns):
        self.node = left
        self.conns =  conns

    @classmethod
    def from_str(cls, inpt: str) -> "Connection":
        left = int(inpt[:inpt.find("-")])
        conns = [int(y) for y in inpt[inpt.find("-")+1:].split(",")]
        return cls(left, conns)

def count_from_edge(grid: Grid) -> dict[int, int]:
    distances = {}
    left_to_search = set()
    # first find corners and edges
    for left in grid.nodes.keys():
        if len(grid.nodes[left]) == 2 or len(grid.nodes[left]) == 3:
            distances[left] = 0
        else:
            left_to_search.add(left)
    
    # now for each in left_to_search, use min(conns)+1. Iterate until none left
    while left_to_search:
        new_left_to_search = set()
        for left in left_to_search:
            minn = math.inf
            for right in grid.nodes[left]:
                if right in distances and distances[right] < minn:
                    minn = distances[right]
            if minn == math.inf:
                new_left_to_search.add(left)
            else:
                distances[left] = minn + 1
        left_to_search = new_left_to_search

    return distances


def count_to_edge(grid: Grid) -> dict[int, int]:
    print("*")
    log.debug(grid)
    print("*")
    distances = {}
    visited = set()

    def count_single_edge(left: int, frm: int = None) -> int:
        visited.add(left)
        log.debug(f"** Start for {left} **")
        if left in distances:
            log.debug(f"  found in dict")
            return distances[left]
        num_conns = len(grid.nodes[left])
        if num_conns == 2 or num_conns == 3:
            log.debug(f"  found via count")
            distances[left] = 0
            return 0
        else:
            if left == 1671:
                print("break")
            log.debug(f"  searching")
            minn = math.inf 
            for s in grid.nodes[left]:
                if s in visited:
                    continue
                dist = count_single_edge(s, frm=left)
                if dist < minn:
                    minn = dist
            assert(minn != math.inf)
            log.debug(f"  found {minn + 1}")
            return minn + 1
            # return min([count_single_edge(x) for x in grid.nodes[left] if x not in visted])+1
    
    for left in grid.nodes.keys():
        distances[left] = count_single_edge(left)

    return distances


def make_connections(inpt: list[Connection]) -> Grid:
    ret = {}
    for conn in inpt:
        left = conn.node
        log.debug(f"{left} - {conn.conns}")
        if not left in ret:
            ret[left] = set(conn.conns)
        else:
            ret[left].update(set(conn.conns))
        for right in conn.conns:
            if not right in ret:
                ret[right] = set([left])
            else:
                ret[right].update(set([left]))
    return Grid(ret)

def part1(inpt: list[str]) -> int:
    log.debug(inpt)
    grid = make_connections(inpt)
    grid.print()
    distances = count_from_edge(grid)
    print(distances)
    maxx = 0
    max_id = None
    for i in distances.keys():
        if distances[i] > maxx:
            max_id = i

    return max_id


def part2(inpt: list[str]) -> int:
    pass

def parse(raw: str) -> list[Connection]:
    return [Connection.from_str(line) for line in raw.split()]

if __name__ == "__main__":
    utils.run()
