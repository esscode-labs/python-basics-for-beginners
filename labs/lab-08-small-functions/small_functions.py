"""Lab 8: four small functions, one job each.

line_total(price, quantity)      price times quantity, rounded to 2 decimals
apply_discount(total, percent)   take percent off, rounded to 2 decimals; percent outside 0..100 raises ValueError
is_open(day, hour)               True when open: Mon-Sat hours 7 to 17, Sunday hours 8 to 13 (day is "mon".."sun")
split_evenly(cents, people)      a list of shares in cents that add up to cents; the first shares get the extra cents
"""


def line_total(price, quantity):
    # TODO
    pass


def apply_discount(total, percent):
    # TODO
    pass


def is_open(day, hour):
    # TODO
    pass


def split_evenly(cents, people):
    # TODO
    pass


# The first test you write: a line that stops the program with an error when the answer is wrong.
assert line_total(3.5, 4) == 14.0, "line_total(3.5, 4) should be 14.0"
