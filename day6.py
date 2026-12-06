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
    frontier = set()
    # first find corners and edges
    for left in grid.nodes.keys():
        if len(grid.nodes[left]) == 2 or len(grid.nodes[left]) == 3:
            distances[left] = 0
            frontier.add(left)
    
    # now expand from each newly found node
    while frontier:
        new_frontier = set()
        for left in frontier:
            for right in grid.nodes[left]:
                if right not in distances:
                    distances[right] = distances[left]+1
                    new_frontier.add(right)
        frontier = new_frontier

    return distances

def bfs(grid: Grid, start_node: int) -> dict[int, int]:
    # if start_node == end_node:
    #     return 0
    distances = {start_node: 0}
    frontier = set([start_node])
    # first find corners and edges
    # for left in grid.nodes.keys():
    #     if len(grid.nodes[left]) == 2 or len(grid.nodes[left]) == 3:
    #         distances[left] = 0
    #         frontier.add(left)
    
    # now expand from each newly found node
    dist = 0
    while frontier:
        new_frontier = set()
        for left in frontier:
            for right in grid.nodes[left]:
                if left == right:
                    continue
                if right in distances:
                    continue
                # if right == end_node:
                    # distances[right] = dist+1
                    # return dist+1
                new_frontier.add(right)
                distances[right] = dist+1
        frontier = new_frontier
        dist += 1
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


def find_corners(grid: Grid) -> list[int]:
    corners = []
    for left in grid.nodes.keys():
        if len(grid.nodes[left]) == 2:
            corners.append(left)
    return corners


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
            maxx = distances[i]
            max_id = i

    return max_id


def calc_r_c(distsA: dict[int, int], distsB: dict[int, int], L: int, node: int) -> tuple[int, int]:
    dA = distsA[node]
    dB = distsB[node]
    r = (dA + dB - L) / 2
    c = (dA - dB + L) / 2
    return (r,c)

def part2(inpt: list[str]) -> int:
    grid = make_connections(inpt)
    corners = find_corners(grid)
    L = math.sqrt(len(grid.nodes)) - 1
    print(f"L: {L}")
    a = corners[0]
    b = None
    distsA = bfs(grid, a)
    for i in range(len(corners)):
        if distsA[corners[i]] == L:
            b = corners[i]
    # print(f"A: {a}, b: {b}")
    distsB = bfs(grid, b)
    # for i in corners:
    #     print(f"{i}: {calc_r_c(distsA, distsB, L, i)}")

    expected = {1: (47,30), 2: (29,59), 3: (56,35)}
    # for rot in [(1,1),(-1,1),(-1,-1),(1,-1)]:
        # try this rotation
    c1 = calc_r_c(distsA, distsB, L, 1)
    c2 = calc_r_c(distsA, distsB, L, 2)
    c3 = calc_r_c(distsA, distsB, L, 3)
    print(c1)
    print(c2)
    print(c3)
    return 0

def parse(raw: str) -> list[Connection]:
    return [Connection.from_str(line) for line in raw.split()]

if __name__ == "__main__":
    utils.run()
