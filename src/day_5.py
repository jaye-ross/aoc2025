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
            #assert int(start) < int(end)
            if int(start) > int(end):
                start, end = end, start
            fresh_ids.append(Range(int(start), int(end)))
        else:
            available_ids.append(item)

    fresh_ids.sort(key = lambda item: (item.start, item.end))

    return fresh_ids, available_ids


def part_1(input: list[str]) -> int:
    fresh_ids, available_ids = parse_input(input)

    count = 0
    for aid in available_ids:
        for fid in fresh_ids:
            if fid.start <= int(aid) <= fid.end:
                count += 1
                break

    return count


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
