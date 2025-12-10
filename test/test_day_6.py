from src.day_6 import *


def test_part_1():
    with open("data/day_6_test") as f:
        input = f.read().splitlines()
        assert part_1(input) == 4277556


def test_transform_values():
    assert transform_values(['64 ', '23 ', '314']) == ['4','431','623']
    assert transform_values([' 51', '387', '215']) == ['175','581','32']


def test_parse_input_part_2():
    with open("data/day_6_test") as f:
        input = f.read().splitlines()
        assert tokenize_by_vertical_whitespace(input) == [
            ["123","328"," 51","64 "],
            [" 45","64 ","387","23 "],
            ["  6","98 ","215","314"]
        ]

def test_part_2():
    with open("data/day_6_test") as f:
        input = f.read().splitlines()
        assert part_2(input) == 3263827
