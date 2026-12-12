def discount_percent(subtotal):
    if subtotal >= 1000:
        return 10
    elif subtotal >= 500:
        return 5
    else:
        return 0