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


def count_zero_passes(rotation_magnitude: int, direction: str, num_positions: int = 100,
                      start_position: int = 50) -> int:
    """
    Determines how many times a combination lock passes 0.

    Args:
        rotation_magnitude: The total number of clicks/steps rotated (R).
        direction: "right" (clockwise) or "left" (counter-clockwise).
        num_positions: Total positions (N).
        start_position: The starting number (S).

    Returns:
        The total count of times the lock passes the 0/99 boundary.
    """

    R = rotation_magnitude
    N = num_positions
    S = start_position

    if direction == "R":
        passes = (R + S) // N

    elif direction == "L":
        if R < S or (S == 0 and R < N):
            # If rotation doesn't complete the first revolution, no passes occur.
            return 0

        passes = 1 + (R - S) // N


    return passes


def part_2(inputs: list[str]) -> int:
    position = 50
    max_num = 100

    count_zeros = 0

    #print("")
    for input in inputs:
        direction, offset = input[0], int(input[1:])
        count_zeros += count_zero_passes(offset, direction, max_num, position)
        if direction == "L":
            position = (position - offset) % max_num
        elif direction == "R":
            position = (position + offset) % max_num

        #print(f"{input}, {position}, {count_zeros}")

    return count_zeros


def aocp2(instructions):
    position = 50
    zero_hits = 0

    for instruction in instructions:
        direction = instruction[0]
        distance = int(instruction[1:])

        full_cycle = (distance // 100)
        if (full_cycle > 0):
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
        print(f"Part 2: {part_2(input)}") # 6796 too high
        print(f"Part 2 (from reddit): {aocp2(input)}")
