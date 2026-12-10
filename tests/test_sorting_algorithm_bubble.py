import pytest

from algorithms.Algorithms.sorting_algorithm import SortingSolution

def test_normal() -> None:
    arr = [6, 1, -1, 3, 2, -5, 4]
    solution = SortingSolution(arr)
    solution.bubble_sort()

    assert solution.sorted_data == sorted(arr)

def test_empty() -> None:
    arr = []
    solution = SortingSolution(arr)
    solution.bubble_sort()

    assert solution.sorted_data == []

def test_float() -> None:
    arr = [1.1, 2.2, 4.3, 7.4, 5.5, 6.6, -11.11, -67.67, 67.676767677]
    solution = SortingSolution(arr)
    solution.bubble_sort()

    assert solution.sorted_data == sorted(arr)

def test_float_and_int() -> None:
    arr = [1, 2.2, 4.3, 7, 5.5, 6.6, -11, -67.67, 67.676767677]
    solution = SortingSolution(arr)
    solution.bubble_sort()

    assert solution.sorted_data == sorted(arr)

def test_incorrect_type() -> None:
    arr = [1, 2, "3", 4]
    solution = SortingSolution(arr)

    with pytest.raises(TypeError):
        solution.bubble_sort()


def test_big() -> None:
    arr = [_ for _ in range(1000)]
    solution = SortingSolution(arr)
    solution.bubble_sort()

    assert solution.sorted_data == sorted(arr)

