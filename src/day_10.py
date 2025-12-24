import re
import pulp


def tokenize_line(line: str):
    # 1. Extract Square Brackets content: [ ... ]
    square_brackets = re.findall(r'\[(.*?)\]', line)
    processed_brackets = [light for light in square_brackets[0]]

    # 2. Extract Parentheses content: ( ... )
    tuples_raw = re.findall(r'\((.*?)\)', line)
    processed_tuples = [tuple(map(int, t.split(','))) for t in tuples_raw]
    
    # 3. Parse target values
    target_match = re.search(r'\{(.*?)\}', line)
    targets = [int(x) for x in target_match.group(1).split(',')]
    
    return (processed_brackets, processed_tuples, targets)


def minimum_set_cover(target, buttons, empty = None):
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


### Part 2

def solve_cumulative_sum(bracket, buttons, targets):
    # 1. Initialize PuLP
    prob = pulp.LpProblem("Minimize_Total_Presses", pulp.LpMinimize)

    # 2. Decision Variables: How many times to press each button (Integer >= 0)
    btn_vars = pulp.LpVariable.dicts("Btn", range(len(buttons)), lowBound=0, cat=pulp.LpInteger)

    # 3. Objective: Minimize the total number of presses
    prob += pulp.lpSum([btn_vars[i] for i in range(len(buttons))])

    # 4. Constraints: Sum of hits for each index must match the target value
    for idx, target_val in enumerate(targets):
        # Sum of (Number of times button i is pressed) for all buttons containing this index
        relevant_sum = pulp.lpSum([btn_vars[i] for i, b_tuple in enumerate(buttons) if idx in b_tuple])
        prob += relevant_sum == target_val

    # 5. Solve
    prob.solve(pulp.PULP_CBC_CMD(msg=0))

    if pulp.LpStatus[prob.status] == 'Optimal':
        return int(pulp.value(prob.objective))
    else:
        print("No solution possible to reach these exact sums.")
        return 0
        

def part_2(input_lines: list[str]):
    return sum(
        solve_cumulative_sum(*tokenize_line(line))
        for line in input_lines
    )


if __name__ == "__main__":
    with open("../data/day_10") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 2: {part_2(input)}")