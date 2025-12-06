from src.day_4 import *


def test_create_grid():
    input = ["12","34"]
    assert create_grid(input) == {
        (0,0): "1",
        (0,1): "2",
        (1,0): "3",
        (1,1): "4"
    }


def test_roll_is_accessible():
    # accessible case
    input = [
        "...",
        "@@@",
        "..."
    ]
    coord = (1, 1)
    assert roll_is_accessible(coord,create_grid(input)) == True

    # accessible case
    input = [
        ".@.",
        "@@@",
        "..."
    ]
    assert roll_is_accessible(coord,create_grid(input)) == True

    # inaccessible case
    input = [
        "@@@",
        "@@@",
        "@@@"
    ]
    assert roll_is_accessible(coord,create_grid(input)) == False

    # inaccessible case
    input = [
        "...",
        "@@.",
        "@@@"
    ]
    assert roll_is_accessible(coord,create_grid(input)) == False


def test_part_1():
    with open("data/day_4_test") as f:
        input = f.read().splitlines()
        assert part_1(input) == 13


def test_part_2():
    with open("data/day_4_test") as f:
        input = f.read().splitlines()
        assert part_2(input) == 43
