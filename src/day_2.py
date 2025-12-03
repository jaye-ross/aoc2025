from dataclasses import dataclass


@dataclass
class Range:
    start: int
    end: int


def parse_range_input(ranges: str) -> list[Range]:
    return [Range(*map(int, range.split("-"))) for range in ranges.split(",")]


def is_invalid(num: int) -> bool:
    snum = str(num)
    if len(snum) % 2 == 1:
        return False
    else:
        sep = len(snum) // 2
        return snum[0:sep] == snum[sep:]


def sum_invalid_ids(r: Range, invalid_function = is_invalid) -> int:
    return sum(num for num in range(r.start, r.end+1) if invalid_function(num))


def partition_string_by_loop(text: str, size: int) -> list[str]:
    """
    Partitions a string into a list of substrings of the specified size.
    The last part may be shorter if the string length is not divisible by size.
    """
    if size <= 0:
        raise ValueError("Size must be a positive integer.")

    parts = []
    # Start at 0, stop at the end of the string, increment by 'size'
    for i in range(0, len(text), size):
        # Slice the string from index i up to i + size
        parts.append(text[i: i + size])

    return parts


def is_invalid_repeated(num: int) -> int:
    snum = str(num)
    for i in range(1, len(snum)):
        if len(snum) % i == 0 and len(set(partition_string_by_loop(snum, i))) == 1:
            return True
    return False


def part_1(ranges: str) -> int:
    return sum(sum_invalid_ids(r) for r in parse_range_input(ranges))


def part_2(ranges: str) -> int:
    return sum(sum_invalid_ids(r, is_invalid_repeated) for r in parse_range_input(ranges))


if __name__ == "__main__":
    with open("../data/day_2_part_1") as f:
        input = f.read().strip()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 1: {part_2(input)}")
