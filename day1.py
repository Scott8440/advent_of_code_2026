import utils


def main():
    inpt = utils.listify_int(utils.get_input(1))
    counts = {}
    for val in inpt:
        if val in counts:
            counts[val] += 1
        else:
            counts[val] = 1

    top3 = [(0, 0), (0, 0), (0, 0)]
    for val in counts:
        count = counts[val]
        if count > top3[0][1]:
            top3[2] = top3[1]
            top3[1] = top3[0]
            top3[0] = (val, count)
            continue
        if count > top3[1][1]:
            top3[1] = top3[0]
            top3[0] = (val, count)
            continue
        if count > top3[2][1]:
            top3[0] = (val, count)

    min3 = [(0, len(counts)), (0, len(counts)), (0, len(counts))]
    for val in counts:
        count = counts[val]
        if count < min3[0][1]:
            min3[2] = min3[1]
            min3[1] = min3[0]
            min3[0] = (val, count)
            continue
        if count < min3[1][1]:
            min3[1] = min3[0]
            min3[0] = (val, count)
            continue
        if count < min3[2][1]:
            min3[0] = (val, count)

    print(top3)
    print(top3[0][0] * top3[1][0] * top3[2][0])

    print(min3)
    print(min3[0][0] * min3[1][0] * min3[2][0])


if __name__ == "__main__":
    main()
