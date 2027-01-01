"""Lab 9: a stock dictionary and a set of flavours.

parse_menu(text)                  'croissant,3.50' lines become {'croissant': 3.5}; blank lines are skipped
add_stock(stock, name, quantity)  add to the item (a new item starts at 0); change stock in place and return it
remove_stock(stock, name, qty)    True on success; False and NO change when the item is unknown or there are too few
low_stock(stock, limit)           sorted names of items with fewer than limit in stock
unique_flavours(orders)           sorted list of the different flavours (use a set)
"""


def parse_menu(text):
    # TODO
    pass


def add_stock(stock, name, quantity):
    # TODO
    pass


def remove_stock(stock, name, quantity):
    # TODO
    pass


def low_stock(stock, limit):
    # TODO
    pass


def unique_flavours(orders):
    # TODO
    pass


if __name__ == "__main__":
    with open("menu.txt", encoding="utf-8") as handle:
        print(parse_menu(handle.read()))
