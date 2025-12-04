import itertools


def find_max_voltage(battery_bank: str) -> int:
    batteries = list(battery_bank)
    max_index, max_value = max(enumerate(batteries[:len(batteries)-1]), key=lambda item: item[1])
    return max_value + max(batteries[max_index+1:])


def find_max_voltage_n_combinations(battery_bank: str, n_combinations: int = 12) -> int:
    max_voltage = ""
    combination_generator = itertools.combinations(range(len(battery_bank)), n_combinations)
    for i, batteries in enumerate(combination_generator):
        voltage = "".join([battery_bank[battery] for battery in batteries])
        if voltage > max_voltage:
            max_voltage = voltage
    return max_voltage


def find_max_voltage_part_2(battery_bank: str) -> int:
    batteries = list(battery_bank)

    # find start
    max_index, max_value = max(enumerate(batteries[:len(batteries)-12+1]), key=lambda item: item[1])
    max_voltage = max_value
    n = len(batteries)

    while len(max_voltage) < 12:
        batteries = batteries[max_index+1:]
        max_index, max_value = max(enumerate(batteries[:len(batteries)-12+1+len(max_voltage)]), key=lambda item: item[1])
        max_voltage += max_value

    return max_voltage


def part_1(banks: list[str]) -> int:
    return sum(int(find_max_voltage(bank)) for bank in banks)


def part_2(banks: list[str]) -> int:
    return sum(int(find_max_voltage_part_2(bank)) for bank in banks)


if __name__ == "__main__":
    with open("../data/day_3_part_1") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 2: {part_2(input)}")
