import math


def part_1(inputs: list[str]) -> int:
    position = 50
    max_num = 100

    count_zeros = 0

    for input in inputs:
        direction, offset = input[0], int(input[1:])
        if direction == "L":
            position -= offset
        else:
            position += offset
        position %= max_num
        if position == 0:
            count_zeros += 1

    return count_zeros


def part_2(instructions):
    position = 50
    zero_hits = 0

    for instruction in instructions:
        direction = instruction[0]
        distance = int(instruction[1:])

        full_cycle = (distance // 100)
        if full_cycle > 0:
            zero_hits += full_cycle

        remainder = distance % 100
        old = position

        if direction == 'R':
            if (old + remainder) > 99:
                zero_hits = zero_hits + 1
            position = (old + remainder) % 100

        if direction == 'L':
            if old != 0 and old <= remainder:
                zero_hits = zero_hits + 1
            position = (old - remainder) % 100

    return zero_hits


if __name__ == "__main__":
    with open("../data/day_1_part_1") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 2: {part_2(input)}")
