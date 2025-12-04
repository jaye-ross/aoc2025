import itertools
from typing import List


def find_max_voltage(battery_bank: str) -> int:
    batteries = list(battery_bank)
    max_index, max_value = max(enumerate(batteries[:len(batteries)-1]), key=lambda item: item[1])
    return max_value + max(batteries[max_index+1:])


def find_max_voltage_greedy_selection(battery_bank: str, sequence_length: int = 12) -> str:
    """
    Greedily selects the highest available digit to build a sequence of a specified length.

    This simulation finds the highest digit within the current required search window,
    appends it to the result, and shifts the search window forward.

    Args:
        battery_bank: The string of digits (e.g., '123987...').
        sequence_length: The required length of the final sequence (default 12).

    Returns:
        The resulting sequence as a string.
    """

    if len(battery_bank) < sequence_length:
        return ""

    # Convert the string to a list of digits (strings) for easy indexing
    batteries: List[str] = list(battery_bank)
    result_sequence: List[str] = []

    # 1. Initialize Pointers
    current_search_start_index = 0
    # The end of the initial search window. It should only extend as far as needed
    # to allow the *rest* of the required sequence to be built.
    search_window_end = len(batteries) - sequence_length

    # 2. Main Selection Loop
    while len(result_sequence) < sequence_length:
        # Define the end of the available window for the current search.
        # This is the last index we can select and still have enough digits
        # remaining to complete the sequence.

        # The number of digits we still need to select:
        # required_remaining = sequence_length - len(result_sequence)

        # The search window must end at the index where exactly
        # (required_remaining - 1) digits are left after it.
        required_remaining_length = sequence_length - len(result_sequence)

        # The end of the search window shifts right as the required remaining length shrinks
        search_window_end = len(batteries) - required_remaining_length + 1

        # Slice of the battery bank to search in this iteration
        current_search_slice = batteries[current_search_start_index: search_window_end]

        # Use max(enumerate(...)) to find the index and value of the highest digit
        # key=lambda item: item[1] ensures sorting is by the digit string value
        # result_tuple is (relative_index_in_slice, max_digit_string)
        relative_max_index, max_digit = max(
            enumerate(current_search_slice),
            key=lambda item: item[1]
        )

        # Convert relative index back to absolute index in the original batteries list
        absolute_max_index = current_search_start_index + relative_max_index

        # 3. Update State
        result_sequence.append(max_digit)

        # Shift the start of the next search window to the position *after* the selected digit
        current_search_start_index = absolute_max_index + 1

    # 4. Final Result
    return "".join(result_sequence)


def part_1(banks: list[str]) -> int:
    return sum(int(find_max_voltage(bank)) for bank in banks)


def part_2(banks: list[str]) -> int:
    return sum(int(find_max_voltage_greedy_selection(bank)) for bank in banks)


if __name__ == "__main__":
    with open("../data/day_3_part_1") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 2: {part_2(input)}")
