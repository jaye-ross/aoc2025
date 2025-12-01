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

if __name__ == "__main__":
    with open("../data/day_1_part_1") as f:
        print(f"Part 1: {part_1(f.read().splitlines())}")
