import pytest

from src.calculator import average, divide, parse_count, sum_to_n


def test_sum_to_n_inclusive():
    assert sum_to_n(5) == 15


def test_divide_rejects_zero_denominator():
    with pytest.raises(ValueError, match="denominator must not be zero"):
        divide(8, 0)


def test_average_rejects_empty_values():
    with pytest.raises(ValueError, match="values must not be empty"):
        average([])


def test_parse_count_returns_int():
    assert parse_count("7") == 7
    assert isinstance(parse_count("7"), int)
