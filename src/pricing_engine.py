from src.calculator import apply_percent_discount, protect_minimum_total, round_currency
from src.discount_engine import combine_discount_rates, coupon_discount_amount
from src.order_rules import tiered_quantity_discount_rate
from src.utils import normalize_quantity
from src.validation import validate_member_discount_rate, validate_order_items


def calculate_final_price(
    items,
    member_discount_rate: float = 0.0,
    coupon_code=None,
    minimum_total: float = 0.0,
) -> float:
    validate_member_discount_rate(member_discount_rate)
    validate_order_items(items)

    subtotal = 0.0
    total_quantity = 0
    for item in items:
        quantity = normalize_quantity(item["quantity"])
        total_quantity += quantity
        subtotal += quantity * item["unit_price"]

    combined_rate = combine_discount_rates(
        member_discount_rate,
        tiered_quantity_discount_rate(total_quantity),
    )
    discounted_total = apply_percent_discount(subtotal, combined_rate)
    discounted_total -= coupon_discount_amount(coupon_code, discounted_total)
    protected_total = protect_minimum_total(discounted_total, minimum_total)
    return round_currency(protected_total)
