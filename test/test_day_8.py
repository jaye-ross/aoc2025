from src.day_8 import *


def test_part_1():
    with open("data/day_8_test") as f:
        assert part_1(f.read().splitlines(), max_pairs=10) == 40


def test_part_2():
    with open("data/day_8_test") as f:
        assert part_2(f.read().splitlines()) == 25272
