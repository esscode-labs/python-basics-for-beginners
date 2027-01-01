"""Lab 10: read errors, then handle the ones you expect."""


def parse_quantity(text):
    """Return a whole number above zero, or raise ValueError with a clear message."""
    try:
        quantity = int(text)
    except ValueError:
        raise ValueError("quantity must be a whole number above zero")
    if quantity < 1:
        raise ValueError("quantity must be a whole number above zero")
    return quantity


def safe_average(numbers):
    """Average rounded to 2 decimals, or None for an empty list."""
    try:
        return round(sum(numbers) / len(numbers), 2)
    except ZeroDivisionError:
        return None


def price_of(menu, name):
    """The price of an item, or None when it is not on the menu."""
    try:
        return menu[name]
    except KeyError:
        return None
