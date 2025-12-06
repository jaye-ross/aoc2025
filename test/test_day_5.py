from src.day_5 import *


def test_part_1():
    with open("data/day_5_test") as f:
        input = f.read().splitlines()
        assert part_1(input) == 3


def test_part_2():
    pass
