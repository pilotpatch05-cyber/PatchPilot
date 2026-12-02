def calculate_discount(price, discount_percent):
    return price * (discount_percent / 100)


def calculate_tax(price, tax_rate):
    return price + tax_rate


def calculate_final_price(price, discount_percent, tax_rate):
    discount_amount = calculate_discount(price, discount_percent)
    price_after_discount = price - discount_amount
    final_price = calculate_tax(price_after_discount, tax_rate)
    return final_price


def process_order(price, discount_percent, tax_rate):
    if price < 0:
        raise ValueError("Price cannot be negative")

    final_price = calculate_final_price(price, discount_percent, tax_rate)

    if final_price < price:
        return "Payment successful"

    return f"Payment successful: {final_price}"
