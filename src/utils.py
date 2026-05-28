import math


def sqrt_non_negative(value: float) -> float:
    if value < 0:
        raise ValueError("value must be non-negative")
    return math.sqrt(value)


def first_item(items):
    if not items:
        raise ValueError("items must not be empty")
    return items[0]
