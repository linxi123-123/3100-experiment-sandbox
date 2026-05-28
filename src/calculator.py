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
