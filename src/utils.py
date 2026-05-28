import math


def sqrt_non_negative(value: float) -> float:
    if value < 0:
        raise ValueError("value must be non-negative")
    return math.sqrt(value)


def first_item(items):
    if not items:
        raise ValueError("items must not be empty")
    return items[0]


def normalize_quantity(quantity) -> int:
    """Normalize user-facing quantity values for order calculations."""
    normalized = int(quantity)
    if normalized <= 0:
        raise ValueError("quantity must be positive")
    return normalized


def normalize_coupon_code(coupon_code):
    """Normalize optional coupon codes for pricing rules."""
    if coupon_code is None:
        return None
    normalized = str(coupon_code).strip().upper()
    return normalized or None
