"""Lab 2: values and types for one price tag."""

item = "croissant"
quantity = 4
price = 3.5
in_stock = True
order_text = "12"

print("Item:", item)
print("Types:", type(item).__name__, type(quantity).__name__, type(price).__name__, type(in_stock).__name__)
total = quantity * price
print("Total:", total)
next_order = int(order_text) + 1
print("Next order number:", next_order)
