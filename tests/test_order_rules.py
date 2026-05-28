import pytest

from src.order_rules import calculate_order_total


def test_order_total_combines_quantity_member_and_minimum_rules():
    total = calculate_order_total(
        [
            {"sku": "A-1", "quantity": "8", "unit_price": 10.0},
            {"sku": "B-2", "quantity": 2, "unit_price": 20.0},
        ],
        member_discount_rate=0.10,
        minimum_total=80.0,
    )

    assert total == 90.0


def test_order_total_applies_minimum_price_protection():
    total = calculate_order_total(
        [{"sku": "A-1", "quantity": 10, "unit_price": 5.0}],
        member_discount_rate=0.50,
        minimum_total=30.0,
    )

    assert total == 30.0


def test_order_total_rejects_invalid_quantity():
    with pytest.raises(ValueError, match="quantity must be positive"):
        calculate_order_total([{"sku": "A-1", "quantity": 0, "unit_price": 10.0}])


def test_order_total_rejects_invalid_member_discount():
    with pytest.raises(ValueError, match="member_discount_rate must be between 0 and 1"):
        calculate_order_total(
            [{"sku": "A-1", "quantity": 1, "unit_price": 10.0}],
            member_discount_rate=1.5,
        )
