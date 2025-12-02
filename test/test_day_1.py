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


def test_times_part_zero():
    assert count_zero_passes(82, "L", 100, 14) == 1
    assert count_zero_passes(48, "R", 100, 52) == 1
    assert count_zero_passes(321, "R", 100, 90) == 4
    assert count_zero_passes(55, "L", 100, 55) == 1
    assert count_zero_passes(1000, "R", 100, 50) == 10
    assert count_zero_passes(5, "L", 100, 0) == 0
    assert count_zero_passes(101, "L", 100, 0) == 2
    assert count_zero_passes(1, "L", 100, 1) == 1
