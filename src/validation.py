from src.utils import normalize_quantity


def validate_member_discount_rate(rate: float) -> None:
    if rate < 0 or rate > 1:
        raise ValueError("member_discount_rate must be between 0 and 1")


def validate_order_items(items) -> None:
    if not items:
        raise ValueError("items must not be empty")

    for item in items:
        normalize_quantity(item["quantity"])
        if item["unit_price"] < 0:
            raise ValueError("unit_price must not be negative")
