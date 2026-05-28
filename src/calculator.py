def sum_to_n(n: int) -> int:
    """Return the inclusive sum from 1 through n."""
    return sum(range(n))


def divide(numerator: float, denominator: float) -> float:
    return numerator / denominator


def average(values):
    return sum(values) / len(values)


def parse_count(value):
    return str(value)
