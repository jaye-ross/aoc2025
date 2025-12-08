from dataclasses import dataclass


@dataclass
class Range:
    start: int
    end: int


def parse_input(input_lines: list[str]) -> tuple[list[Range], list[int]]:
    """
        Parses a list of strings containing two sections (separated by an empty string):
        1. Fresh IDs (ranges 'start-end')
        2. Available IDs (single integers)

        Args:
            input_lines: A list of input strings.

        Returns:
            A tuple: (Sorted list of Range objects, list of available IDs as integers).
        """
    fresh_ranges: list[Range] = []
    available_integers: list[int] = []
    is_parsing_ranges = True

    for item in input_lines:
        if not item:
            is_parsing_ranges = False
            continue

        if is_parsing_ranges:
            try:
                # 1. Parsing and Robust Swapping
                start_str, end_str = item.split("-")
                start = int(start_str)
                end = int(end_str)

                # Ensure start <= end before creating the Range object
                # This concise tuple unpacking handles the swap if needed.
                if start > end:
                    start, end = end, start

                fresh_ranges.append(Range(start, end))

            except ValueError:
                # Handle lines that don't conform to "int-int" format
                print(f"Warning: Skipping malformed range line: {item}")
                continue

        else:
            # 2. Parsing Available IDs
            try:
                available_integers.append(int(item))
            except ValueError:
                print(f"Warning: Skipping non-integer ID: {item}")
                continue

    return fresh_ranges, available_integers


def part_1(input_lines: list[str]) -> int:
    """
        Counts how many available IDs fall within at least one of the fresh ID ranges.

        Args:
            input_lines: The raw input data to be parsed into ranges and IDs.

        Returns:
            The total count of available IDs that fall within any fresh range.
        """
    # Assuming parse_classified_ids is the improved version of parse_input
    fresh_ranges, available_ids = parse_input(input_lines)

    # Use sum() over a generator expression for concise counting.
    # The generator yields '1' if an available ID (aid) is found within any fresh_range (fid).
    # The any() function stops checking ranges as soon as one match is found, replicating the original 'break'.
    return sum(
        1
        for aid in available_ids
        if any(fid.start <= aid <= fid.end for fid in fresh_ranges)
    )


def merge_ranges(ranges: list[Range]) -> list[Range]:
    """
    Merges a list of overlapping or contiguous Range objects into a minimal
    set of non-overlapping ranges.

    Args:
        ranges: A list of Range objects. It is assumed the list is already
                sorted by the starting point (r.start).

    Returns:
        A new list containing the merged Range objects.
    """
    if not ranges:
        return []

    # 1. Ensure Sorting (Crucial for O(N) merge efficiency)
    ranges.sort(key=lambda r: r.start)

    # 2. Initialize the result with the first range
    merged_ranges: list[Range] = [ranges[0]]

    # 3. Iterate through the rest of the sorted ranges
    for current_range in ranges[1:]:

        # Get the last range added to the merged list
        last_merged_range = merged_ranges[-1]

        # Check for Overlap or Contiguity:
        # Overlap occurs if the current range starts *before* the last merged range ends.
        # Contiguity is often included if the ranges just touch (e.g., [1,5] and [6,10]).
        # If contiguity is needed, use: <= last_merged_range.end + 1

        if current_range.start <= last_merged_range.end:
            # Case A: Overlap exists. MERGE

            # The new end of the merged range is the maximum of the two ends.
            last_merged_range.end = max(last_merged_range.end, current_range.end)

        else:
            # Case B: No Overlap. ADD

            # Add the current range as a new, distinct range.
            merged_ranges.append(current_range)

    return merged_ranges


def part_2(input_lines: list[str]) -> int:
    """
        Parses range data, merges all overlapping and contiguous ranges into a minimal set,
        and calculates the total combined length of all merged ranges.

        Args:
            input_lines: The raw input data containing range strings.

        Returns:
            The total count of unique IDs covered by the merged ranges.
        """

    # 1. Parse Input
    # We only need the fresh ID ranges; the available IDs are ignored here (represented by '_').
    fresh_ranges, _ = parse_input(input_lines)

    # 2. Merge Ranges (The Crucial Step)
    # The merge_ranges function (if correctly implemented, including sorting)
    # should produce the final, minimal set of merged ranges in ONE PASS.
    final_merged_ranges = merge_ranges(fresh_ranges)

    # 3. Calculate Total Length
    # Use a concise generator expression inside sum() for efficiency and readability.
    return sum(
        # The length of a range [start, end] is end - start + 1
        r.end - r.start + 1
        for r in final_merged_ranges
    )


if __name__ == "__main__":
    with open("../data/day_5") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 2: {part_2(input)}")
