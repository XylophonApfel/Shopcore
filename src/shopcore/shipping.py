def calculate_shipping_costs(total_price: float) -> float:
    versandkosten = 0

    if total_price <= 0:
        raise ValueError("Price cannot be negative")
    elif total_price < 50:
        versandkosten = 4.90
    else:
        versandkosten = 0

    total_price = total_price + versandkosten

    return total_price
