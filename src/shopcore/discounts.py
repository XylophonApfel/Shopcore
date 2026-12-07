def apply_discount(total, code):
    if total <= 0:
        raise ValueError("Price cannot be negative")

    code = code.upper().strip()

    if code == "SAVE10":
        total = total * 0.9
    # else:
    # raise ValueError("Ungültiger Code")
    return total
