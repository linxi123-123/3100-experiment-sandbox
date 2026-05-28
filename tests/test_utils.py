import pytest

from src.utils import first_item, sqrt_non_negative


def test_sqrt_rejects_negative_number():
    with pytest.raises(ValueError, match="value must be non-negative"):
        sqrt_non_negative(-1)


def test_first_item_rejects_empty_list():
    with pytest.raises(ValueError, match="items must not be empty"):
        first_item([])
