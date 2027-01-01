"""Lab 9: a stock dictionary and a set of flavours."""


def parse_menu(text):
    """Turn lines like 'croissant,3.50' into {'croissant': 3.5}. Blank lines are skipped."""
    menu = {}
    for line in text.splitlines():
        if line.strip() == "":
            continue
        name, price = line.rsplit(",", 1)
        menu[name.strip()] = float(price)
    return menu


def add_stock(stock, name, quantity):
    """Add quantity to the item (a new item starts at 0). Changes stock in place and returns it."""
    stock[name] = stock.get(name, 0) + quantity
    return stock


def remove_stock(stock, name, quantity):
    """Remove quantity. Returns True on success; False (and no change) when unknown or too few."""
    if name not in stock or stock[name] < quantity:
        return False
    stock[name] = stock[name] - quantity
    return True


def low_stock(stock, limit):
    """Sorted names of items with fewer than limit in stock."""
    return sorted(name for name, quantity in stock.items() if quantity < limit)


def unique_flavours(orders):
    """Sorted list of the different flavours in the orders."""
    return sorted(set(orders))


if __name__ == "__main__":
    with open("menu.txt", encoding="utf-8") as handle:
        print(parse_menu(handle.read()))
