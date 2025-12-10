import operator
from collections import defaultdict
from functools import reduce
from typing import Callable


# Define the set of available operations for safe lookup
OPERATION_MAP: dict[str, Callable[[int, int], int]] = {
    '+': operator.add,
    '*': operator.mul
}


def transform_values(values: list[str]) -> list[str]:
    ordered_values = [value[::-1] for value in values]
    max_len = max(len(value) for value in ordered_values)

    new_values = []
    for i in range(max_len):
        item = ""
        for value in ordered_values:
            item += value[i]

        new_values.append(item.replace(" ", ""))
    return new_values


def tokenize_by_vertical_whitespace(input_lines: list[str]) -> list[list[str]]:
    """
    Parses a grid of characters (input_lines) into tokens (strings) 
    by accumulating characters vertically until a column consisting only 
    of whitespace/empty characters is encountered.

    Args:
        input_lines: A list of strings representing the input grid. 
                     The last line is assumed to be an operator line and is ignored 
                     in the vertical accumulation process.

    Returns:
        A list of lists, where each inner list contains the tokens 
        (e.g., numbers) found in the corresponding row.
    """
    if not input_lines:
        return []

    # Separate data rows from the implicit operator/last row
    data_rows = input_lines[:-1]
    n_rows = len(data_rows)
    n_cols = len(data_rows[0])

    # Initialize the current vertical accumulation for each row.
    # We use a standard list since we know the size (n_rows).
    current_tokens: list[str] = [""] * n_rows

    # Initialize the final result structure (list of lists, one for each row)
    final_output: list[list[str]] = [[] for _ in range(n_rows)]

    # 1. Iterate through columns (0 to n_cols - 1)
    for col_index in range(n_cols):

        # 2. Extract the column slice (list of characters)
        # Note: We only check the data rows (not the last line).
        col_chars: list[str] = [data_rows[row_index][col_index] for row_index in range(n_rows)]

        # Check if the column is a separator (all whitespace/empty)
        is_separator = all(not char.strip() for char in col_chars)

        if not is_separator:
            # Case 1: Not a separator, accumulate characters
            for row_index, char in enumerate(col_chars):
                current_tokens[row_index] += char

        else:
            # Case 2: Separator encountered, "flush" the accumulated tokens
            for row_index, token in enumerate(current_tokens):
                # Only add non-empty tokens (handles initial empty strings)
                if token:
                    final_output[row_index].append(token)

            # Reset accumulation for the next token group
            current_tokens = [""] * n_rows

    # 3. Final Flush: Append any remaining accumulated tokens
    for row_index, token in enumerate(current_tokens):
        if token:
            final_output[row_index].append(token)

    # The final structure is already a list of lists, sorted by row index.
    return final_output


def part_1(input_lines: list[str], invert_math = False) -> int:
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
    tokenized_data = tokenize_by_vertical_whitespace(input_lines) + [input_lines[-1].split()]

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
        if invert_math:
            str_values = transform_values(str_values)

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


def part_2(input_lines: list[str]):
    return part_1(input_lines, True)


if __name__ == "__main__":
    with open("../data/day_6") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 2: {part_2(input)}")
