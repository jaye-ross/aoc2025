from dataclasses import dataclass, astuple
from shapely.geometry import Polygon


@dataclass
class Coordinate:
    x: int
    y: int


def area(c1, c2):
    return (1+abs(c1.x-c2.x))*(1+abs(c1.y-c2.y))


def bounding_box(c1, c2):
    x1, y1 = astuple(c1)
    x2, y2 = astuple(c2)
    return Polygon([(x1, y1), (x2, y1), (x2, y2), (x1, y2)])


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
    # get coordinates
    coordinates = [Coordinate(*[int(item) for item in line.split(",")]) for line in input_lines]

    # make path (polygon)
    poly = Polygon(map(astuple, coordinates))
    
    # check every pair of coordinates for polygon intersection
    n = len(coordinates)
    return max(
        area(coordinates[i], coordinates[j])
        for i in range(n-1)
        for j in range(i+1,n)
        if poly.covers(bounding_box(coordinates[i], coordinates[j]))
    )


if __name__ == "__main__":
    with open("../data/day_9") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 2: {part_2(input)}")
