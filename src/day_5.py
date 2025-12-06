from dataclasses import dataclass


@dataclass
class Range:
    start: int
    end: int


def parse_input(input: list[str]):
    fresh_ids, available_ids = [], []
    add_to_fresh = True
    for item in input:
        if item == "":
            add_to_fresh = False
        elif add_to_fresh:
            start, end = item.split("-")
            fresh_ids.append(Range(int(start), int(end)))
        else:
            available_ids.append(item)

    return fresh_ids, available_ids


def part_1(input: list[str]):
    fresh_ids, available_ids = parse_input(input)

    count = 0
    for aid in available_ids:
        for fid in fresh_ids:
            if fid.start <= int(aid) <= fid.end:
                count += 1
                break

    return count


def part_2():
    pass


if __name__ == "__main__":
    with open("../data/day_5") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        #print(f"Part 2: {part_2(input)}")
