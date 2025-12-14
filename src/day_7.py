from typing import List, Tuple
from functools import cache

GridType = List[List[str]]


def handle_split_propagation(grid: GridType, row_idx: int, col_idx: int) -> int:
    """
    Handles the 'split' event at (row_idx, col_idx). 
    It modifies the grid by propagating "|" to adjacent cells in the next row 
    and returns 1 if a split occurred, 0 otherwise.

    Returns:
        1 if a split occurred (i.e., '|' met '^'), 0 otherwise.
    """
    n_rows = len(grid)
    n_cols = len(grid[0])

    # Check bounds for the next row
    next_row_idx = row_idx + 1
    if next_row_idx >= n_rows:
        return 0  # Cannot propagate beyond the grid boundary

    # Check the state of the cell one step down
    target_char = grid[next_row_idx][col_idx]

    is_split = False

    if target_char == "^":
        # SPLIT OCCURS
        is_split = True

        # Propagate '|' to the next row, one column left and right

        # Left propagation
        left_col = col_idx - 1
        if left_col >= 0:
            grid[next_row_idx][left_col] = "|"

        # Right propagation
        right_col = col_idx + 1
        if right_col < n_cols:
            grid[next_row_idx][right_col] = "|"

    else:
        # Simple flow: If it hits anything else, continue flow as '|'
        grid[next_row_idx][col_idx] = "|"

    return 1 if is_split else 0


def part_1(input_lines: List[str]) -> int:
    """
    Simulates a vertical flow through the grid, propagating the flow symbol ('|')
    and counting split events ('|' hitting '^').

    Args:
        input_lines: The initial grid configuration as a list of strings.

    Returns:
        The total count of split events.
    """
    # Initialize the grid as a mutable list of lists
    grid: GridType = [[char for char in row] for row in input_lines]

    n_rows = len(grid)
    if n_rows == 0:
        return 0

    total_split_count: int = 0

    # Iterate through rows up to the second-to-last row (as we modify i+1)
    for i in range(n_rows - 1):
        for j in range(len(grid[i])):

            value = grid[i][j]

            if value == "S":
                # Start: Only propagates to the cell directly below
                grid[i + 1][j] = "|"

            elif value == "|":
                # Flow: Handles general propagation and split events
                split_occurred = handle_split_propagation(grid, i, j)
                total_split_count += split_occurred

    return total_split_count
                

def part_2(input_lines: list[str]) -> int:
    grid: GridType = [[char for char in row] for row in input_lines]
    
    @cache
    def helper(position: tuple[int,int]):
        n_rows = len(grid)
        n_cols = len(grid[0])
        
        if position[0] == n_rows-1:
            return 1
        else:
            row, col = position
            total = 0
            if grid[row+1][col] == "^":
                if col-1 >= 0:
                    total += helper((row+1,col-1))
                if col+1 < n_cols:
                    total += helper((row+1,col+1))
            elif grid[row+1][col] == ".":
                total += helper((row+1,col))
        return total
    
    # find position of S
    start_position = (0, grid[0].index("S"))
    return helper(start_position)


if __name__ == "__main__":
    with open("../data/day_7") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 2: {part_2(input)}")
