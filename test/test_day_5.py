from src.day_5 import *


def test_part_1():
    with open("data/day_5_test") as f:
        input = f.read().splitlines()
        assert part_1(input) == 3


def test_part_2():
    with open("data/day_5_test") as f:
        input = f.read().splitlines()
        assert part_2(input) == 14

    with open("data/day_5_test_2") as f:
        input = f.read().splitlines()
        assert part_2(input) == 16

    with open("data/day_5_test_3") as f:
        input = f.read().splitlines()
        assert part_2(input) == 19

    with open("data/day_5_test_4") as f:
        input = f.read().splitlines()
        assert part_2(input) == 202