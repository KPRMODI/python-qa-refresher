def calculate_discount(price, is_member):
    """
    Returns the discounted price.
    Members receive a 10% discount.
    """
    if is_member == True:
        return price * 0.90
    else:
        return price
