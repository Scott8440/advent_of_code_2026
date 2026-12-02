import logging
import os
import sys
import urllib.request

logging.basicConfig(
    level=logging.DEBUG if os.environ.get("DEBUG") else logging.INFO,
    format="%(levelname)s %(funcName)s: %(message)s",
)
log = logging.getLogger("aoc")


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


if __name__ == "__main__":
    day = int(sys.argv[1])
    print(get_input(day), end="")
