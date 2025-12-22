from src.day_10 import *


def test_apply_button():
    lights = ["."]
    button = (0,)
    assert apply_button(lights, button) == ["#"]
    
    lights = [".","."]
    button = (0,)
    assert apply_button(lights, button) == ["#","."]
    
    lights = ["#","."]
    button = (0,)
    assert apply_button(lights, button) == [".","."]


def test_minimum_set_cover():
    target = ['.', '#', '#', '.']
    buttons = [(3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)]
    assert minimum_set_cover(target, buttons) == 2
    
    target = ['.', '.', '.', '#', '.']
    buttons = [(0, 2, 3, 4), (2, 3), (0, 4), (0, 1, 2), (1, 2, 3, 4)]
    assert minimum_set_cover(target, buttons) == 3
    
    target = ['.', '#', '#', '#', '.', '#']
    buttons = [(0, 1, 2, 3, 4), (0, 3, 4), (0, 1, 2, 4, 5), (1, 2)]
    assert minimum_set_cover(target, buttons) == 2
    

def test_part_1():
    with open("data/day_10_test") as f:
        assert part_1(f.read().splitlines()) == 7


#def test_part_2():
#    with open("data/day_10_test") as f:
#        assert part_2(f.read().splitlines()) == 21