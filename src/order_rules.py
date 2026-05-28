from src.calculator import apply_percent_discount, protect_minimum_total
from src.utils import normalize_quantity


QUANTITY_DISCOUNT_THRESHOLD = 10
QUANTITY_DISCOUNT_RATE = 0.15


def tiered_quantity_discount_rate(total_quantity: int) -> float:
    if total_quantity >= QUANTITY_DISCOUNT_THRESHOLD:
        return QUANTITY_DISCOUNT_RATE
    return 0.0


def calculate_order_total(
    items,
    member_discount_rate: float = 0.0,
    minimum_total: float = 0.0,
) -> float:
    """Calculate an order total with quantity and member discount rules."""
    if member_discount_rate < 0 or member_discount_rate > 1:
        raise ValueError("member_discount_rate must be between 0 and 1")

    subtotal = 0.0
    total_quantity = 0

    for item in items:
        quantity = normalize_quantity(item["quantity"])
        total_quantity += quantity
        subtotal += quantity * item["unit_price"]

    discount_rate = member_discount_rate
    if total_quantity >= QUANTITY_DISCOUNT_THRESHOLD:
        discount_rate += QUANTITY_DISCOUNT_RATE

    discounted_total = apply_percent_discount(subtotal, min(discount_rate, 1.0))
    protected_total = protect_minimum_total(round(discounted_total, 2), minimum_total)
    return round(protected_total, 2)
