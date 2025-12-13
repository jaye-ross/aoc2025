def part_1(input_lines: list[str]) -> int:
    grid = [[char for char in row] for row in input_lines]
    split_count: int = 0
    
    for i, row in enumerate(grid):
        if i == len(grid)-1:
            break
        
        for j, value in enumerate(row):
            if value == "S":
                grid[i+1][j] = "|"
            elif value == "|":
                if grid[i+1][j] == "^":
                    split_count += 1
                    if i+1 < len(input_lines):
                        if j-1 >= 0:
                            grid[i + 1][j - 1] = "|"
                        if j+1 < len(row):
                            grid[i + 1][j + 1] = "|"
                else:
                    grid[i+1][j] = "|"
    
    return split_count
                

def part_2():
    pass


if __name__ == "__main__":
    with open("../data/day_7") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        #print(f"Part 2: {part_2(input)}")
