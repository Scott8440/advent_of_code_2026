import utils
from utils import log

DAY = 8

SEED = "nrjgmfpv"
START = 1492
LENGTH = 16
TARGET = 100000000000000 + START

def compute_step(step: int, seed: str) -> str:
    # start at the Nth letter and copy N letters from there in reverse order to the end
    to_copy = seed[step-1:step+step-1]
    return seed+"".join(reversed(to_copy))

def part1(inpt: list[int]) -> str:
    seed = SEED
    step = 1
    while len(seed) < START+LENGTH+1:
        seed = compute_step(step, seed)
        step += 1
    print(step)
    return seed[START-1:START-1+LENGTH]


def part2(inpt: list[int]) -> int:
    seed = SEED
    N = 1
    seen = {}
    last_seen = {}
    # while N < 10000:
    while len(seed) < TARGET:
        # print(f"N: {N}, len(seed): {len(seed)}, {round(len(seed) / TARGET, 2)}")
        if len(seed) > LENGTH+1:
            phrase = seed[N-1:N-1+LENGTH]
            # print(f"At N={N}: {phrase}")
            if phrase in seen:
                last = seen[phrase][-1]
                seen[phrase].append(N)
                arr = seen[phrase]
                # print(f"Repeated Phrase: {phrase}, {last} - {N}, difference: {N-last}")
                # print(seen[phrase])
                if (len(seen[phrase]) == 2):
                    """
                    Repeated Phrase: pfmrjnvpfgmpfmgn, 2424 - 2496, difference: 72
                        [2424, 2496]
                        DEBUG part2: [72]
                        ***first time seen***
                        predict: this will next be seen at 2496+73
                    """
                    # print("***first time seen***")
                    # print(f"Last: {last}")
                    differences = [arr[i + 1] - arr[i] for i in range(len(arr) - 1)]
                    diff = differences[-1]
                    # log.debug(differences)
                    predicted = last
                    while predicted < TARGET:
                        print(f"  {predicted}")
                        predicted = predicted+diff
                        if predicted == TARGET:
                            return phrase
                        diff += 1
                    print(f"diff from TARGET: {predicted-TARGET}")



                # print(f"REPEATED PHRASE: {phrase}: {seen[phrase]}")
            else:
                # print("new phrase")
                seen[phrase] = [N]
                # last_seen[phrase] = N
                # seen[phrase] = [N]
        seed = compute_step(N, seed)
        N += 1

    return seed[TARGET-1:TARGET-1+LENGTH]

    pass

parse = utils.listify_str

if __name__ == "__main__":
    utils.run()
