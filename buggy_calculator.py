def calculate_discount(price, discount_percent):
    return price * discount_percent


def calculate_tax(price, tax_rate):
    return price + tax_rate


def calculate_final_price(price, discount_percent, tax_rate):
    discounted_price = calculate_discount(price, discount_percent)
    tax = calculate_tax(discounted_price, tax_rate)
    return price - discounted_price + tax


def process_order(price, discount_percent, tax_rate):
    if price < 0:
        raise ValueError("Price cannot be negative")

    final_price = calculate_final_price(price, discount_percent, tax_rate)

    if final_price < price:
        return "Payment successful"

    return f"Payment successful: {final_price}" 

# Automatic webhook re-test
