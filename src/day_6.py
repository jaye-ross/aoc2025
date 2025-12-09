import operator
from functools import reduce
from typing import Callable


def parse_input(input: list[str]) -> list[list[str]]:
    return [line.split() for line in input]


# Define the set of available operations for safe lookup
OPERATION_MAP: dict[str, Callable[[int, int], int]] = {
    '+': operator.add,
    '*': operator.mul
}


def part_1(input_lines: list[str]) -> int:
    """
    Parses input data and calculates a total score by applying an operation
    (add or multiply) across the values in each column, determined by the
    operator found in the last row.

    Args:
        input_lines: The raw input data.

    Returns:
        The grand total of all column calculations.
    """

    # Assuming parse_input is the simplified version that returns List[List[str]]
    # Example: [['1', '2', '3'], ['4', '5', '6'], ['+', '*']]
    tokenized_data = parse_input(input_lines)

    if not tokenized_data:
        return 0

    # 1. Separate Values from Operators
    # Unpack the last row (containing operators) and the remaining rows (containing values)
    # The last element is the operators, the rest are the values.
    *value_rows, operator_row = tokenized_data

    # 2. Transpose and Calculate
    total_score = 0

    # zip() transposes the data: it yields a tuple for each column, where the
    # last item in the tuple is the operator for that column.
    # Example: ('1', '4', '+'), ('2', '5', '*'), ...
    column_data_with_op = zip(*value_rows, operator_row)

    for *str_values, op_symbol in column_data_with_op:

        # 3. Look up and apply the operation
        op_func = OPERATION_MAP.get(op_symbol)

        if not op_func:
            # Handle unexpected operator symbols gracefully
            print(f"Warning: Skipping column with unknown operator '{op_symbol}'")
            continue

        # Convert string values to integers
        int_values = map(int, str_values)

        # Reduce the column to a single result using the determined operation
        column_result = reduce(op_func, int_values)

        total_score += column_result

    return total_score


def part_2():
    pass


if __name__ == "__main__":
    with open("../data/day_6") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        #print(f"Part 2: {part_2(input)}")
