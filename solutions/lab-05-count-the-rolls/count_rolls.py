"""Lab 5: count the rolls with a for loop and a while loop."""

ROLLS_PER_TRAY = 6

trays = int(input())
total = 0
for number in range(1, trays + 1):
    print(f"Tray {number}: {ROLLS_PER_TRAY} rolls")
    total = total + ROLLS_PER_TRAY
print("Total from trays:", total)

extra = 0
line = input().strip()
while line != "done":
    extra = extra + int(line)
    line = input().strip()
print("Extra rolls:", extra)
print("Grand total:", total + extra)
