import itertools

grid_type = dict[tuple[int, int], str]

def create_grid(input: list[str]) -> grid_type:
    return {
        (row, col): input[row][col]
        for row in range(len(input))
        for col in range(len(input[0]))
    }


def roll_is_accessible(row: int, col: int, grid: grid_type):
    count = 0
    for coord in list(itertools.product([-1,0,1], repeat=2)):
        if coord == (0,0):
            continue
        elif grid.get((row+coord[0], col+coord[1])) == "@":
            count += 1

        if count >= 4:
            return False

    return True


def part_1(input: list[str]) -> int:
    grid = create_grid(input)

    # brute force solution
    count = 0
    for row in range(len(input)):
        for col in range(len(input[0])):
            if grid.get((row,col)) == "@" and roll_is_accessible(row, col, grid):
                count += 1

    return count


def part_2(input: list[str]):
    pass


if __name__ == "__main__":
    with open("../data/day_4") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 2: {part_2(input)}")
