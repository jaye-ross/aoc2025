from src.day_3 import *


def test_find_max_voltage():
    assert find_max_voltage("987654321111111") == "98"
    assert find_max_voltage("811111111111119") == "89"
    assert find_max_voltage("234234234234278") == "78"
    assert find_max_voltage("818181911112111") == "92"


def test_part_1():
    input = [
        "987654321111111",
        "811111111111119",
        "234234234234278",
        "818181911112111"
    ]
    assert part_1(input) == 357


def test_part_2():
    pass
