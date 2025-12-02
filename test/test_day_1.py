from src.day_1 import *

input = [
    "L68",
    "L30",
    "R48",
    "L5",
    "R60",
    "L55",
    "L1",
    "L99",
    "R14",
    "L82"
]


def test_part_1():
    assert part_1(input) == 3


def test_part_2():
    assert part_2(input) == 6
