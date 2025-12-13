from typing import Union

coordinate = tuple[int,int]

# Define type aliases for clarity
Coordinate = tuple[int, int]
Grid = dict[Coordinate, str]
StartCoordinate = Union[Coordinate, str]  # Use str for the initial empty value or Coordinate


def initialize_grid_and_start(input_lines: list[str]) -> tuple[Coordinate, Grid]:
    """
    Converts a list of string rows into a coordinate-based dictionary grid 
    and identifies the starting coordinate 'S'.

    Args:
        input_lines: A list of strings, where each string represents a row in the grid.

    Returns:
        A tuple containing: (The (row, col) coordinate of 'S', The grid dictionary).
    """

    grid: Grid = {}
    # Initialize start with a type that can be confirmed later (e.g., None)
    # Using None is safer than "" when expecting a tuple type.
    start_coord: Coordinate | None = None

    for row_index, row_str in enumerate(input_lines):
        # Use enumerate on the inner loop for j (column index)
        for col_index, char in enumerate(row_str):

            coord = (row_index, col_index)
            grid[coord] = char

            if char == "S":
                start_coord = coord

    # Optional: Add a check to ensure the start coordinate was found
    if start_coord is None:
        raise ValueError("Error: Starting point 'S' not found in the input grid.")

    # Return the identified starting coordinate and the completed grid
    return start_coord, grid


def part_1(input_lines: list[str]) -> int:
    start, grid = initialize_grid_and_start(input_lines)
    


def part_2():
    pass


if __name__ == "__main__":
    with open("../data/day_7") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        #print(f"Part 2: {part_2(input)}")
