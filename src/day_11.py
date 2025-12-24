from collections import defaultdict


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
    pass


if __name__ == "__main__":
    with open("../data/day_11") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        #print(f"Part 2: {part_2(input)}")