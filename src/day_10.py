import re
import pulp


def tokenize_line(line: str):
    # 1. Extract Square Brackets content: [ ... ]
    square_brackets = re.findall(r'\[(.*?)\]', line)
    processed_brackets = [light for light in square_brackets[0]]

    # 2. Extract Parentheses content: ( ... )
    tuples_raw = re.findall(r'\((.*?)\)', line)
    processed_tuples = [tuple(map(int, t.split(','))) for t in tuples_raw]
    
    return (processed_brackets, processed_tuples)


def minimum_set_cover(target, buttons):
    # Map target symbols to binary: # = 1 (on), . = 0 (off)
    target_vals = [1 if val == "#" else 0 for val in target]

    # Initialize the minimization problem
    prob = pulp.LpProblem("Minimize_Presses", pulp.LpMinimize)

    # 1. Decision Variables: btn_i is 1 if pressed, 0 otherwise
    btn_vars = pulp.LpVariable.dicts("Btn", range(len(buttons)), cat=pulp.LpBinary)

    # 2. Helper Variables: Used to handle XOR (Modulo 2) logic
    # sum = 2k + target ensures that if target is 1, sum is odd; if 0, sum is even.
    k_vars = pulp.LpVariable.dicts("k", range(len(target)), lowBound=0, cat=pulp.LpInteger)

    # 3. Objective: Minimize the total count of button variables set to 1
    prob += pulp.lpSum([btn_vars[i] for i in range(len(buttons))])

    # 4. XOR Constraints for every index in the target string
    for idx, val in enumerate(target_vals):
        # Identify which buttons touch this specific index
        sum_of_relevant_buttons = pulp.lpSum([btn_vars[i] for i, b_tuple in enumerate(buttons) if idx in b_tuple])

        # Standard XOR/Parity Constraint formula:
        # Sum = 2k + target
        prob += sum_of_relevant_buttons == 2 * k_vars[idx] + val

    # 5. Solve silently
    prob.solve(pulp.PULP_CBC_CMD(msg=0))

    # 6. Return the result
    if pulp.LpStatus[prob.status] == 'Optimal':
        return int(pulp.value(prob.objective))
    else:
        return None  # No solution possible


def part_1(input_lines: list[str]):
    return sum(
        minimum_set_cover(*tokenize_line(line))
        for line in input_lines
    )


def part_2(input_lines: list[str]):
    pass


if __name__ == "__main__":
    with open("../data/day_10") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        #print(f"Part 2: {part_2(input)}")