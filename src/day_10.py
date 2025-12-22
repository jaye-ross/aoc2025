import re
from functools import cache


def tokenize_line(line: str):
    # 1. Extract Square Brackets content: [ ... ]
    square_brackets = re.findall(r'\[(.*?)\]', line)
    processed_brackets = [light for light in square_brackets[0]]

    # 2. Extract Parentheses content: ( ... )
    tuples_raw = re.findall(r'\((.*?)\)', line)
    processed_tuples = [tuple(map(int, t.split(','))) for t in tuples_raw]
    
    return (processed_brackets, processed_tuples)


def apply_button(lights, button):
    l = lights[:]
    for b in button:
        l[b] = "#" if l[b] == "." else "."
    return l


def minimum_set_cover(target, buttons):
    lengths = set()
    
    def helper(buttons_helper, lights, acc):
        if lights == target:
             lengths.add(len(acc))
        else:
            for i, button in enumerate(buttons_helper):
                b = buttons_helper[:]
                del b[i]
                helper(b, apply_button(lights, button), [*acc, button])
            
    helper(buttons, ["."]*len(target), [])
    return min(lengths)
    

def part_1(input_lines: list[str]):
    total = 0
    for i, line in enumerate(input_lines):
        print(f"Working on line: {i+1} of {len(input_lines)}")
        total += minimum_set_cover(*tokenize_line(line))
    return total


def part_2(input_lines: list[str]):
    pass


if __name__ == "__main__":
    with open("../data/day_10") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        #print(f"Part 2: {part_2(input)}")