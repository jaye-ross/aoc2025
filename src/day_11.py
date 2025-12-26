from collections import defaultdict
from functools import cache


def map_inputs(input_lines):
    mappings = defaultdict(set)
    
    for line in input_lines:
        # 1. parse lines into key and values
        key, values = line.split(": ")
        values = [item.replace(" ","") for item in values.split(" ")]
        
        # 2. add values to key
        mappings[key].update(values)
    
    return mappings
    


def part_1(input_lines: list[str]):
    data = map_inputs(input_lines)
    
    def helper(root, seen):
        if root == "out":
            return 1
        else:
            return sum(
                helper(neighbor, {*seen, neighbor})
                for neighbor in data[root]
                if neighbor not in seen
            )

    return helper("you", set())


def part_2(input_lines: list[str]):
    data = map_inputs(input_lines)

    @cache
    def helper(root, seen, has_fft, has_dac):
        if root == "out" and has_fft and has_dac:
            return 1
        elif root == "out":
            return 0
        else:
            return sum(
                helper(neighbor, (*seen, neighbor), has_fft or (root == "fft"), has_dac or (root == "dac"))
                for neighbor in data[root]
                if neighbor not in seen
            )

    return helper("svr", tuple(), False, False)


if __name__ == "__main__":
    with open("../data/day_11") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 2: {part_2(input)}")