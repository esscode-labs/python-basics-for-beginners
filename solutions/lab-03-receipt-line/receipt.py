"""Lab 3: read an item, a quantity and a price, print one receipt line."""

print("Item name?")
name = input().strip()
print("Quantity?")
quantity_text = input().strip()
print("Unit price?")
price_text = input().strip()

if not quantity_text.isdigit():
    print("Quantity must be a whole number")
else:
    quantity = int(quantity_text)
    price = float(price_text)
    total = quantity * price
    print(f"{name:<12}{quantity:>3} x {price:>6.2f} = {total:>8.2f}")
