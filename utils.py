import importlib
import logging
import os
import re
import sys
import urllib.request

logging.basicConfig(
    level=logging.DEBUG if os.environ.get("DEBUG") else logging.INFO,
    format="%(levelname)s %(funcName)s: %(message)s",
)
log = logging.getLogger("aoc")


def run() -> None:
    main = sys.modules["__main__"]
    part1 = getattr(main, "part1")
    part2 = getattr(main, "part2")
    parse = getattr(main, "parse", lambda raw: raw)
    day = int(re.search(r"day(\d+)", main.__file__).group(1))
    tests = importlib.import_module(f"tests.day{day}_tests").tests
    args = sys.argv[1:]
    if "-r" not in args:
        ok = True
        for i, (raw, exp1, exp2) in enumerate(tests):
            data = parse(raw)
            for n, fn, exp in ((1, part1, exp1), (2, part2, exp2)):
                if exp is None:
                    continue
                log.debug(f"====RUNNING TEST {i}====")
                got = fn(data)
                ok = ok and got == exp
                print(
                    f"test {i} part {n}: {'ok' if got == exp else 'FAIL'} {f"(got {got}, expected {exp})" if not (got == exp) else ""}"
                )
        if not ok or "-t" in args:
            return
    data = parse(get_input(day))
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


def get_input(day: int) -> str:
    session = os.environ["AOC_SESSION"]
    req = urllib.request.Request(
        f"https://adventofcode.com/2026/day/{day}/input",
        headers={
            "Cookie": f"session={session}",
            "User-Agent": "github.com/Scott8440/aoc-scripts by scott8440@gmail.com",
        },
    )

    with urllib.request.urlopen(req, timeout=10) as resp:
        return resp.read().decode()


def listify_int(inpt: str) -> list[int]:
    return [int(line.strip()) for line in inpt.split()]


def listify_str(inpt: str) -> list[str]:
    return [line.strip() for line in inpt.split()]


def listify_str_lists(inpt: str) -> list[list[str]]:
    return [list(line.strip()) for line in inpt.split("\n")]


if __name__ == "__main__":
    day = int(sys.argv[1])
    print(get_input(day), end="")
