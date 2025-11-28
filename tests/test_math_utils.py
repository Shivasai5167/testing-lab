# tests
import pytest

from src.math_utils import safe_divide, mean, moving_average


def test_safe_divide_normal_case():
    assert safe_divide(10, 2) == 5


def test_safe_divide_with_default_on_zero_division():
    assert safe_divide(10, 0, default=0) == 0


def test_safe_divide_raises_on_zero_division_without_default():
    with pytest.raises(ZeroDivisionError):
        safe_divide(10, 0)


# TODO: Use GitHub Copilot to suggest more tests for:
# - negative numbers
def test_safe_divide_negative_numbers():
    assert safe_divide(-10, -2) == 5
    assert safe_divide(-10, 2) == -5
    assert safe_divide(10, -2) == -5

# - floating point values
def test_safe_divide_floats():
    assert safe_divide(5.5, 2.0) == 2.75
    assert safe_divide(-5.5, 2.0) == -2.75
    assert safe_divide(5.5, -2.0) == -2.75
    assert safe_divide(-5.5, -2.0) == 2.75
# - combinations of positive and negative
def test_safe_divide_mixed_signs():
    assert safe_divide(10, -2) == -5
    assert safe_divide(-10, 2) == -5
    assert safe_divide(-10, -2) == 5

def test_mean_basic_list_of_ints():
    assert mean([1, 2, 3, 4]) == 2.5


def test_mean_empty_with_default():
    assert mean([], default=0) == 0


def test_mean_empty_raises_without_default():
    with pytest.raises(ValueError):
        mean([])


# TODO: Ask Copilot to:
# - generate tests for lists of floats
def test_mean_list_of_floats():
    assert mean([1.0, 2.0, 3.0, 4.0]) == 2.5
# - generate tests mixing ints and floats
def test_mean_mixed_ints_and_floats():
    assert mean([1, 2.0, 3, 4.0]) == 2.5
# - generate tests for single-element lists
def test_mean_single_element_list():
    assert mean([5]) == 5


def test_moving_average_basic():
    result = moving_average([1, 2, 3, 4], 2)
    assert result == [1.5, 2.5, 3.5]


def test_moving_average_window_size_greater_than_length():
    assert moving_average([1, 2], 3) == []


def test_moving_average_invalid_window_size():
    with pytest.raises(ValueError):
        moving_average([1, 2, 3], 0)


# TODO: Use Copilot to add more tests:
# - window_size == 1
def test_moving_average_window_size_one():
    result = moving_average([1, 2, 3, 4], 1)
    assert result == [1.0, 2.0, 3.0, 4.0]
# - window_size == len(values)
def test_moving_average_window_size_equals_length():
    result = moving_average([1, 2, 3, 4], 4)
    assert result == [2.5]
# - negative numbers and zeros in the input list
def test_moving_average_with_negatives_and_zeros():
    result = moving_average([0, -1, -2, 3, 4], 2)
    assert result == [-0.5, -1.5, 0.5, 3.5]
# - floating point numbers in the input list
def test_moving_average_with_floats():
    result = moving_average([1.5, 2.5, 3.5, 4.5], 2)
    assert result == [2.0, 3.0, 4.0]
# - very large and very small numbers
def test_moving_average_with_large_and_small_numbers():
    result = moving_average([1e10, 1e-10, 1e10, 1e-10], 2)
    assert result == [5e9 + 5e-11, 5e9 + 5e-11, 5e9 + 5e-11]    

