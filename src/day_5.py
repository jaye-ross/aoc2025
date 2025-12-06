def parse_input(input: list[str]):
    fresh_ids, available_ids = [], []
    add_to_fresh = True
    for item in input:
        if item == "":
            add_to_fresh = False
        elif add_to_fresh:
            fresh_ids.append(item)
        else:
            available_ids.append(item)

    return fresh_ids, available_ids


def part_1(input: list[str]):
    fresh_ids, available_ids = parse_input(input)

    all_fresh_ids = set()
    for id in fresh_ids:
        start, end = id.split("-")
        for i in range(int(start), int(end)+1):
            all_fresh_ids.add(i)

    return sum(
        1
        for item in available_ids
        if int(item) in all_fresh_ids
    )


def part_2():
    pass


if __name__ == "__main__":
    with open("../data/day_5") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        #print(f"Part 2: {part_2(input)}")
