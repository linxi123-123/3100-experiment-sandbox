from src.utils import normalize_coupon_code


COUPON_DISCOUNTS = {
    "SAVE5": 5.0,
    "SAVE20": 20.0,
}


def coupon_discount_amount(coupon_code, subtotal: float) -> float:
    normalized = normalize_coupon_code(coupon_code)
    if not normalized:
        return 0.0
    if normalized not in COUPON_DISCOUNTS:
        raise ValueError("unknown coupon code")
    return min(COUPON_DISCOUNTS[normalized], subtotal)


def combine_discount_rates(member_discount_rate: float, quantity_discount_rate: float) -> float:
    combined_rate = member_discount_rate + quantity_discount_rate
    return min(combined_rate, 1.0)
