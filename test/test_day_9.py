from src.day_9 import *


def test_part_1():
    with open("data/day_9_test") as f:
        assert part_1(f.read().splitlines()) == 50


#def test_part_2():
#    with open("data/day_9_test") as f:
#        assert part_2(f.read().splitlines()) == 21