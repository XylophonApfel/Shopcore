from shopcore.discounts import apply_discount
from shopcore.pricing import calculate_total
from shopcore.shipping import calculate_shipping_costs


def calculate_checkout_total(items, code):
    total = calculate_total(items)
    total_price = apply_discount(total, code)
    price_checkout = calculate_shipping_costs(total_price)
    return price_checkout
