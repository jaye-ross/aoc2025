import math
import operator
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
        if i == 0:
            circuits.append(set([pair.a, pair.b]))
        else:
            # find which circuit each pair is in
            a_circuit, b_circuit = None, None
            for j, circuit in enumerate(circuits):
                if pair.a in circuit:
                    a_circuit = j
                if pair.b in circuit:
                    b_circuit = j
                if a_circuit is not None and b_circuit is not None:
                    break
            
            if a_circuit is None and b_circuit is None:
                circuits.append((set([pair.a, pair.b])))
            elif a_circuit is not None and b_circuit is None:
                circuits[a_circuit].add(pair.b)
            elif a_circuit is None and b_circuit is not None:
                circuits[b_circuit].add(pair.a)
            elif a_circuit is not None and b_circuit is not None and (a_circuit != b_circuit):
                circuits[a_circuit] = circuits[a_circuit] | circuits[b_circuit]
                del circuits[b_circuit]

    # step 3: multiple size of largest three circuits
    circuits.sort(key = lambda item: len(item), reverse=True)
    print(circuits)
    return math.prod(map(len, circuits[0:3]))

def part_2(input_lines: list[str]):
    pass


if __name__ == "__main__":
    with open("../data/day_8") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input,1000)}")
        #print(f"Part 2: {part_2(input)}")
