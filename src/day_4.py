import itertools

coord = tuple[int, int]
grid_type = dict[coord, str]

def create_grid(input: list[str]) -> grid_type:
    return {
        (row, col): input[row][col]
        for row in range(len(input))
        for col in range(len(input[0]))
    }


def roll_is_accessible(coord: coord, grid: grid_type, max_obstacles: int = 3) -> bool:
    """
    Checks if a roll is accessible by counting obstacles ('@') in the 8 neighboring cells.

    Returns False if the number of obstacles is greater than max_obstacles (default 3).
    """
    obstacle_count = 0
    row, col = coord

    # 1. Use itertools.product and filter out the center (0, 0)
    # The generator returns all 9 offset tuples: (-1, -1) to (1, 1)

    # Generate the 8 valid offsets (neighbors) efficiently:
    neighbor_offsets: list[tuple[int, int]] = list(itertools.product([-1, 0, 1], repeat=2))
    neighbor_offsets.remove((0, 0))

    for dr, dc in neighbor_offsets:

        # Calculate the coordinates of the neighbor
        neighbor_coord = (row + dr, col + dc)

        # 2. Use grid.get() which returns None if the key is not found
        if grid.get(neighbor_coord) == "@":
            obstacle_count += 1

        # 3. Exit early if the condition is met
        if obstacle_count > max_obstacles:
            return False

    # If the loop finishes without hitting the limit, the roll is accessible
    return True


def part_1(input: list[str]) -> int:
    grid = create_grid(input)

    return sum(
        1
        for row in range(len(input))
        for col in range(len(input[0]))
        if grid.get((row, col)) == "@" and roll_is_accessible((row, col), grid)
    )


def accessible_rolls(grid: grid_type) -> list[coord]:
    return [
        coord
        for coord in grid
        if grid.get(coord) == "@" and roll_is_accessible(coord, grid)
    ]


def part_2(input: list[str]):
    # initialize variables
    grid = create_grid(input)
    count = 0

    while True:
        # get accessible rolls
        acc = accessible_rolls(grid)
        if len(acc) == 0:
            break
        else:
            count += len(acc)
            # remove accessible rolls
            for roll in acc:
                grid[roll] = "."

    return count


if __name__ == "__main__":
    with open("../data/day_4") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 2: {part_2(input)}")
