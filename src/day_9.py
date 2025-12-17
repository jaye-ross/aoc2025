from dataclasses import dataclass


@dataclass
class Coordinate:
    x: int
    y: int


def area(c1, c2):
    return (1+abs(c1.x-c2.x))*(1+abs(c1.y-c2.y))


def part_1(input_lines: list[str]):
    coordinates = [Coordinate(*[int(item) for item in line.split(",")]) for line in input_lines]
    coordinates.sort(key=lambda item: (item.x, item.y))

    n = len(coordinates)
    return max(
        area(coordinates[i], coordinates[j])
        for i in range(n-1)
        for j in range(i+1,n)
    )


def part_2(input_lines: list[str]):
    pass


if __name__ == "__main__":
    with open("../data/day_9") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 2: {part_2(input)}")
