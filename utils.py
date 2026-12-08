import argparse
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


def _parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    mode = p.add_mutually_exclusive_group()
    mode.add_argument(
        "-t",
        "--test",
        nargs="*",
        type=int,
        metavar="N",
        help="tests only; optionally only test number(s) N",
    )
    mode.add_argument("-r", "--real", action="store_true", help="real input only")
    p.add_argument("-p", "--part", type=int, choices=(1, 2), help="run only this part")
    return p.parse_args()


def run() -> None:
    main = sys.modules["__main__"]
    part1 = getattr(main, "part1")
    part2 = getattr(main, "part2")
    parse = getattr(main, "parse", lambda raw: raw)
    day = int(re.search(r"day(\d+)", main.__file__).group(1))
    tests = importlib.import_module(f"tests.day{day}_tests").tests
    args = _parse_args()
    parts = ((1, part1), (2, part2))
    if args.part:
        parts = (parts[args.part - 1],)

    if not args.real:
        ok = True
        selected = args.test if args.test else range(len(tests))
        for i in selected:
            if not 0 <= i < len(tests):
                print(f"no test {i} (have 0-{len(tests) - 1})")
                return
            raw, *expected = tests[i]
            data = parse(raw)
            for n, fn in parts:
                exp = expected[n - 1]
                if exp is None:
                    continue
                log.debug(f"====RUNNING TEST {i} PART {n}====")
                got = fn(data)
                ok = ok and got == exp
                print(
                    f"test {i} part {n}: "
                    + ("ok" if got == exp else f"FAIL (got {got}, expected {exp})")
                )
        if not ok or args.test is not None:
            return

    data = parse(get_input(day))
    for n, fn in parts:
        print(f"Part {n}: {fn(data)}")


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

def lists_of_strs(inpt: str) -> list[str]:
    return [line.strip() for line in inpt.split("\n") if line]


if __name__ == "__main__":
    day = int(sys.argv[1])
    print(get_input(day), end="")
