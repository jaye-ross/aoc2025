from src.day_12 import *


def test_part_1():
    with open("data/day_12_test") as f:
        assert part_1(f.read().splitlines()) == 2


#def test_part_2():
#    with open("data/day_8_test") as f:
#        assert part_2(f.read().splitlines()) == 21