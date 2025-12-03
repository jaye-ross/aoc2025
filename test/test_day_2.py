from src.day_2 import *


def test_parse_range_input():
    ranges = "11-22,95-115"
    assert parse_range_input(ranges) == [Range(11, 22), Range(95, 115)]


def test_is_invalid():
    assert is_invalid(11) == True
    assert is_invalid(1188511885) == True
    assert is_invalid(38593862) == False


def test_sum_invalid_ids():
    assert sum_invalid_ids(Range(11, 22)) == 33
    assert sum_invalid_ids(Range(95, 115)) == 99
    assert sum_invalid_ids(Range(1188511880, 1188511890)) == 1188511885
    assert sum_invalid_ids(Range(2121212118, 2121212124)) == 0


def test_is_invalid_repeated():
    assert sum_invalid_ids(Range(11,22), is_invalid_repeated) == 33
    assert sum_invalid_ids(Range(565653,565659), is_invalid_repeated) == 565656


def test_part_1():
    ranges = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"
    assert part_1(ranges) == 1227775554


def test_part_2():
    ranges = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"
    assert part_2(ranges) == 4174379265
