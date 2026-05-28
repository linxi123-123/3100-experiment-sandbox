import pytest

from src.discount_engine import coupon_discount_amount
from src.pricing_engine import calculate_final_price
from src.utils import normalize_coupon_code


def test_final_price_combines_member_tier_coupon_and_rounding():
    total = calculate_final_price(
        [
            {"sku": "A-1", "quantity": 8, "unit_price": 12.345},
            {"sku": "B-2", "quantity": "4", "unit_price": 7.89},
        ],
        member_discount_rate=0.10,
        coupon_code=" save5 ",
        minimum_total=50.0,
    )

    assert total == 92.74


def test_final_price_applies_minimum_after_coupon_and_discounts():
    total = calculate_final_price(
        [{"sku": "C-1", "quantity": 10, "unit_price": 4.0}],
        member_discount_rate=0.20,
        coupon_code="SAVE20",
        minimum_total=30.0,
    )

    assert total == 30.0


def test_final_price_rejects_negative_unit_price():
    with pytest.raises(ValueError, match="unit_price must not be negative"):
        calculate_final_price([{"sku": "BAD", "quantity": 1, "unit_price": -1.0}])


def test_coupon_code_normalization_and_lookup():
    assert normalize_coupon_code(" save5 ") == "SAVE5"
    assert coupon_discount_amount(" save5 ", 100.0) == 5.0


def test_unknown_coupon_is_rejected():
    with pytest.raises(ValueError, match="unknown coupon code"):
        calculate_final_price(
            [{"sku": "A-1", "quantity": 1, "unit_price": 10.0}],
            coupon_code="DOES-NOT-EXIST",
        )
