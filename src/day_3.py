def find_max_voltage(battery_bank: str) -> int:
    batteries = list(battery_bank)
    max_index, max_value = max(enumerate(batteries[:len(batteries)-1]), key=lambda item: item[1])
    return max_value + max(batteries[max_index+1:])


def part_1(banks: list[str]) -> int:
    return sum(int(find_max_voltage(bank)) for bank in banks)


def part_2():
    pass


if __name__ == "__main__":
    with open("../data/day_3_part_1") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        #print(f"Part 2: {part_2(input)}")
