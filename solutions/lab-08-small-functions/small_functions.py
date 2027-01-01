"""Lab 8: four small functions, one job each."""


def line_total(price, quantity):
    """Price times quantity, rounded to 2 decimals."""
    return round(price * quantity, 2)


def apply_discount(total, percent):
    """Take percent off the total. The percent must be from 0 to 100."""
    if percent < 0 or percent > 100:
        raise ValueError("percent must be from 0 to 100")
    return round(total * (100 - percent) / 100, 2)


def is_open(day, hour):
    """True when the bakery is open at this hour (Mon-Sat 7 to 17, Sunday 8 to 13)."""
    if day == "sun":
        return 8 <= hour <= 13
    return 7 <= hour <= 17


def split_evenly(cents, people):
    """Split cents into shares that add up exactly; the first shares get the extra cents."""
    base = cents // people
    extra = cents % people
    return [base + 1 if index < extra else base for index in range(people)]


assert line_total(3.5, 4) == 14.0, "line_total(3.5, 4) should be 14.0"
