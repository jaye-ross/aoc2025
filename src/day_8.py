import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Coordinate:
    x: int
    y: int
    z: int


@dataclass
class Pair:
    a: Coordinate
    b: Coordinate
    dist: int


def distance(a, b):
    return math.sqrt(
        (a.x-b.x)**2 +
        (a.y-b.y)**2 +
        (a.z-b.z)**2
    )

def part_1(input_lines: list[str], reps=10):
    # step 0: replace input_lines with Coordinates
    input_lines = [
        Coordinate(*[int(item) for item in line.split(",")]) 
        for line in input_lines
    ]
    
    # step 1: create ordered list of pairings
    pairs = []
    for i, a in enumerate(input_lines[:len(input_lines)-1]):
        for b in input_lines[i+1:]:
            pairs.append(Pair(a, b, distance(a, b)))
    pairs.sort(key = lambda item: item.dist)

    # step 2: for number of reps, connect circuits
    circuits = []
    for i in range(reps):
        pair = pairs[i]
        print(pair)
        if i == 0:
            circuits.append(set([pair.a, pair.b]))
        else:
            added = False
            for circuit in circuits:
                if pair.a in circuit and pair.b in circuit:
                    added = True
                    break
                elif pair.a in circuit or pair.b in circuit:
                    circuit.add(pair.a)
                    circuit.add(pair.b)
                    added = True
                    break
            if not added:
                circuits.append((set([pair.a, pair.b])))

    print("\nPrintign circuits:")
    for circuit in circuits:
        print(circuit)
    # step 3: multiple size of largest three circuits


def part_2(input_lines: list[str]):
    pass


if __name__ == "__main__":
    with open("../data/day_1_part_1") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input)}")
        print(f"Part 2: {part_2(input)}")
