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


def range_iterate(ranges: list[Range]) -> list[Range]:
    id_ranges = [ranges[0]]
    for i, id in enumerate(ranges[1:]):
        # iterate through the ranges in id_range and determine if this range overlaps
        used = False
        for idr in id_ranges:
            #print(f"{id}, {idr}")
            # cases where we do nothing
            if idr.start <= id.start and id.end <= idr.end:
                used = True
                break
            if idr.end < id.start:
                continue
            if id.end < idr.start:
                continue

            ## cases where we do something
            # id is before range start
            if id.start <= idr.start and id.end <= idr.end:
                idr.start = id.start
                used = True
            # id is after range start
            elif idr.start <= id.start and idr.end <= id.end:
                idr.end = id.end
                used = True
            # id is both before start and after end
            elif id.start <= idr.start and idr.end <= id.end:
                idr.start = id.start
                idr.end = id.end
                used = True
        if not used:
            id_ranges.append(id)

    return id_ranges


def part_2(input: list[str]) -> int:
    fresh_ids, _ = parse_input(input)

    id_ranges = range_iterate(fresh_ids)
    n = len(id_ranges)
    while True:
        id_ranges = range_iterate(id_ranges)
        if len(id_ranges) == n:
            break
        n = len(id_ranges)

    count = 0
    for id in id_ranges:
        count += id.end - id.start + 1

    return count



if __name__ == "__main__":
    with open("../data/day_5") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 2: {part_2(input)}")
