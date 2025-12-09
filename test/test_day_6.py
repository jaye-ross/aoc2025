from src.day_6 import *


def test_part_1():
    with open("data/day_6_test") as f:
        input = f.read().splitlines()
        assert part_1(input) == 4277556


def test_part_2():
    pass