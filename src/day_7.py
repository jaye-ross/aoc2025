coordinate = tuple[int,int]

def create_grid(input_lines: list[str]) -> tuple[coordinate, dict[coordinate,str]]:
    start = ""
    grid = {}
    for i, row in enumerate(input_lines):
        for j, col in enumerate(row):
            grid[(i, j)] = col
            if col == "S":
                start = (i, j)
    return start, grid


def part_1(input_lines: list[str]) -> int:
    start, grid = create_grid(input_lines)
    print(start)
    print(grid)


def part_2():
    pass


if __name__ == "__main__":
    with open("../data/day_7") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        #print(f"Part 2: {part_2(input)}")
