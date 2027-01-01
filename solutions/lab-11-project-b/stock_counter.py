"""Copperleaf stock counter: add, remove and report items from typed commands."""

ERROR_QUANTITY = "Error: quantity must be a whole number above zero"


def parse_quantity(text):
    """Return the quantity as an int, or None when it is not a whole number above zero."""
    try:
        quantity = int(text)
    except ValueError:
        return None
    if quantity < 1:
        return None
    return quantity


def add_item(stock, parts):
    """Handle: add <name> <quantity>."""
    if len(parts) != 3:
        return "Error: usage: add <name> <quantity>"
    name = parts[1].lower()
    quantity = parse_quantity(parts[2])
    if quantity is None:
        return ERROR_QUANTITY
    stock[name] = stock.get(name, 0) + quantity
    return f"Added {quantity} {name}. Now {stock[name]}."


def remove_item(stock, parts):
    """Handle: remove <name> <quantity>."""
    if len(parts) != 3:
        return "Error: usage: remove <name> <quantity>"
    name = parts[1].lower()
    quantity = parse_quantity(parts[2])
    if quantity is None:
        return ERROR_QUANTITY
    if name not in stock:
        return f"Error: unknown item {name}"
    if stock[name] < quantity:
        return f"Error: not enough {name} (have {stock[name]}, asked {quantity})"
    stock[name] = stock[name] - quantity
    left = stock[name]
    if left == 0:
        del stock[name]
    return f"Removed {quantity} {name}. Now {left}."


def report(stock):
    """Return the report lines, items sorted by name."""
    if not stock:
        return ["Stock is empty."]
    lines = [f"{name}: {stock[name]}" for name in sorted(stock)]
    lines.append(f"Total: {sum(stock.values())}")
    return lines


def handle(stock, line):
    """Run one command line and return the lines to print."""
    parts = line.split()
    if not parts:
        return []
    command = parts[0].lower()
    if command == "add":
        return [add_item(stock, parts)]
    if command == "remove":
        return [remove_item(stock, parts)]
    if command == "report":
        return report(stock)
    return [f'Error: unknown command "{parts[0]}"']


def main():
    """Read commands until quit or the end of the input."""
    stock = {}
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip().lower() == "quit":
            print("Bye.")
            break
        for text in handle(stock, line):
            print(text)


if __name__ == "__main__":
    main()
