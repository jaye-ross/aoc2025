import operator
from functools import reduce


def parse_input(input: list[str]) -> list[list[str]]:
    return [line.split() for line in input]


def part_1(input: list[str]) -> int:
    data = parse_input(input)
    n_problems = len(data[0])
    n = len(data)-1

    total = 0
    for i in range(n_problems):
        items = []
        for j in range(n):
            items.append(data[j][i])
        op = operator.add if data[n][i] == "+" else operator.mul
        total += reduce(op, map(int, items))
    return total


def part_2():
    pass


if __name__ == "__main__":
    with open("../data/day_6") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        #print(f"Part 2: {part_2(input)}")
