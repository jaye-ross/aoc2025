import math
from collections import defaultdict
from typing import List, Tuple, Dict, Set
from dataclasses import dataclass, field
from functools import reduce


# --- Data Structures ---

@dataclass(frozen=True)
class Coordinate:
    """Represents a 3D point. Frozen=True makes it hashable for use in sets/dicts."""
    x: int
    y: int
    z: int


@dataclass(frozen=True, order=True)
class Pair:
    """Represents a connection between two coordinates with a distance."""
    # Using field(compare=False) ensures sorting/comparison only uses 'dist'
    dist: float = field(compare=True)
    a: Coordinate = field(compare=False)
    b: Coordinate = field(compare=False)


# --- Core Algorithm Helper (Union-Find / Disjoint Set Union) ---

class UnionFind:
    """
    Manages disjoint sets (clusters) with size tracking.
    Uses path compression and union by rank for near-constant time operations.
    """

    def __init__(self, elements: List[Coordinate]):
        # Parent map: maps child -> parent
        self.parent: Dict[Coordinate, Coordinate] = {e: e for e in elements}
        # Rank map: helps keep the tree flat (for efficiency)
        self.rank: Dict[Coordinate, int] = {e: 0 for e in elements}
        # Size map: tracks the size of the set ONLY at the root/representative node
        self.size: Dict[Coordinate, int] = {e: 1 for e in elements}

    def find(self, i: Coordinate) -> Coordinate:
        """Finds the representative (root) of the set containing i (with path compression)."""
        if self.parent[i] == i:
            return i
        # Path compression: make every node point directly to the root
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i: Coordinate, j: Coordinate) -> bool:
        """
        Unites the sets containing i and j (using union by rank and size aggregation).
        Returns True if a merge occurred, False otherwise.
        """
        root_i = self.find(i)
        root_j = self.find(j)

        if root_i != root_j:
            # A merge is necessary.

            # Union by rank: Attach the smaller rank tree to the larger rank tree
            if self.rank[root_i] < self.rank[root_j]:
                # Attach root_i tree to root_j
                self.parent[root_i] = root_j
                # Aggregate sizes: Add the size of the merged tree (root_i) to the new root (root_j)
                self.size[root_j] += self.size[root_i]

            elif self.rank[root_i] > self.rank[root_j]:
                # Attach root_j tree to root_i
                self.parent[root_j] = root_i
                # Aggregate sizes: Add the size of the merged tree (root_j) to the new root (root_i)
                self.size[root_i] += self.size[root_j]

            else:
                # Ranks are equal, attach root_j to root_i and increment root_i's rank
                self.parent[root_j] = root_i
                self.rank[root_i] += 1
                # Aggregate sizes: Add the size of the merged tree (root_j) to the new root (root_i)
                self.size[root_i] += self.size[root_j]

            # In all cases, the size of the old root (root_i or root_j) is no longer relevant 
            # and should not be relied upon.
            return True
        return False

    def get_cluster_size(self, i: Coordinate) -> int:
        """Returns the size of the cluster containing element i."""
        # Find the root of the cluster and look up its size
        root = self.find(i)
        return self.size[root]


# --- Main Logic ---

def distance(a: Coordinate, b: Coordinate) -> float:
    """Calculates the Euclidean distance in 3D space."""
    return math.sqrt(
        (a.x - b.x) ** 2 +
        (a.y - b.y) ** 2 +
        (a.z - b.z) ** 2
    )


def calculate_cluster_product(input_lines: List[str], max_pairs: int, go_until_one_cluster: bool = False) -> int:
    """
    Finds the product of the sizes of the three largest clusters formed
    by connecting the 'max_pairs' closest Coordinates.
    """

    # 0. Parse input lines into Coordinate objects
    coordinates: List[Coordinate] = [
        Coordinate(*map(int, line.split(",")))
        for line in input_lines
    ]

    # 1. Create and sort all possible pairings by distance
    all_pairs: List[Pair] = []
    for i, a in enumerate(coordinates):
        for b in coordinates[i + 1:]:
            all_pairs.append(Pair(distance(a, b), a, b))

    # Pairs are sorted automatically by the 'dist' field due to @dataclass(order=True)
    all_pairs.sort()

    # 2. Use Union-Find to efficiently connect circuits
    uf = UnionFind(coordinates)
    
    if go_until_one_cluster:
        max_pairs = len(all_pairs)

    # Iterate through the first 'max_pairs' closest pairings, regardless of merge status
    # This directly mirrors the original code's loop: for i in range(reps): pair = pairs[i]
    for i in range(min(max_pairs, len(all_pairs))):  # Use min for safety
        pair = all_pairs[i]

        # Attempt to merge the sets containing pair.a and pair.b
        # uf.union() will only return True and perform a merge if they are not already connected.
        uf.union(pair.a, pair.b)
        
        if go_until_one_cluster and uf.get_cluster_size(pair.a) == len(input_lines):
            return pair.a.x * pair.b.x
        

    # 3. Determine cluster sizes

    # Map each element to its set representative (root)
    # The keys in `clusters` will be the set representatives
    clusters: Dict[Coordinate, List[Coordinate]] = defaultdict(list)

    # Group coordinates by their root representative
    for coord in coordinates:
        root = uf.find(coord)
        clusters[root].append(coord)

    # Get the sizes of all resulting clusters
    cluster_sizes = [len(members) for members in clusters.values()]

    # 4. Final calculation
    # Sort the sizes in descending order and take the top 3
    cluster_sizes.sort(reverse=True)

    # Take the product of the largest three cluster sizes
    top_three_sizes = cluster_sizes[:3]

    # Handle case where there are fewer than 3 clusters
    # Use 1 for any missing size to ensure math.prod works correctly
    if len(top_three_sizes) < 3:
        top_three_sizes += [1] * (3 - len(top_three_sizes))

    return math.prod(top_three_sizes)


def part_1(input_lines: list[str], max_pairs=10):
    return calculate_cluster_product(input_lines, max_pairs)


def part_2(input_lines: list[str]):
    return calculate_cluster_product(input_lines, None, True)


if __name__ == "__main__":
    with open("../data/day_8") as f:
        input = f.read().splitlines()
        print(f"Part 1: {part_1(input,1000)}")
        print(f"Part 2: {part_2(input)}")
