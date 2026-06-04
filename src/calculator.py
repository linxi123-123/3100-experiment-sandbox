def sum_to_n(n: int) -> int:
    """Return the inclusive sum from 1 through n."""
    return sum(range(1, n + 1))


def divide(numerator: float, denominator: float) -> float:
    if denominator == 0:
        raise ValueError("denominator must not be zero")
    return numerator / denominator


def average(values):
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


def parse_count(value):
    return int(value)


def apply_percent_discount(amount: float, discount_rate: float) -> float:
    """Return amount after a percentage discount."""
    if discount_rate < 0 or discount_rate > 1:
        raise ValueError("discount_rate must be between 0 and 1")
    return amount * (1 - discount_rate)


def protect_minimum_total(total: float, minimum_total: float) -> float:
    """Ensure a computed total does not drop below a configured minimum."""
    if minimum_total < 0:
        raise ValueError("minimum_total must not be negative")
    return max(total, minimum_total)


def round_currency(amount: float) -> float:
    """Round a currency amount to cents."""
    return round(amount + 1e-9, 2)
