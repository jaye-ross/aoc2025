from src.day_10 import *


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
    
    target = ["#",".",".","."] 
    buttons = [(0,), (1,), (2,), (3,)]
    assert minimum_set_cover(target, buttons) == 1

    target = ["#",".",".","."]  
    buttons = [(1,2,3), (0,2,3), (0,1,3), (0,1,2)]
    assert minimum_set_cover(target, buttons) == 3
    
    target = [".","#",".","."]  
    buttons = [(1,2,3), (0,2,3), (0,1,3), (0,1,2)]
    assert minimum_set_cover(target, buttons) == 3
    

def test_set_cover_infinite_loop():
    target = ["#",".",".",".",".",".","#","#","#","#"]
    buttons = [(6,), (5,7,8), (0,1,3,4,9), (0,2,4,5,6,9), (1,2,8), (0,4,5,7), (4,6), (0,2,3,7,8,9), (1,5,6,9), (0,2,3), (0,2,3,4,6,7,8,9), (3,4,8)]
    assert minimum_set_cover(target, buttons) == 6
    

def test_part_1():
    with open("data/day_10_test") as f:
        assert part_1(f.read().splitlines()) == 7


#def test_part_2():
#    with open("data/day_10_test") as f:
#        assert part_2(f.read().splitlines()) == 21