from dataclasses import dataclass


@dataclass
class Range:
    start: int
    end: int


def parse_range_input(ranges: str) -> list[Range]:
    print(ranges)
    return [Range(*map(int, range.split("-"))) for range in ranges.split(",")]


def is_invalid(num):
    snum = str(num)
    if len(snum) % 2 == 1:
        return False
    else:
        sep = len(snum) // 2
        return snum[0:sep] == snum[sep:]


def sum_invalid_ids(r: Range) -> int:
    return sum(num for num in range(r.start, r.end+1) if is_invalid(num))


def part_1(ranges: str) -> int:
    return sum(sum_invalid_ids(r) for r in parse_range_input(ranges))


def part_2():
    pass


if __name__ == "__main__":
    with open("../data/day_2_part_1") as f:
        input = f.read().strip()
        print(f"Part 1: {part_1(input)}")
