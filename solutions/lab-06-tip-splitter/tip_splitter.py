"""Lab 6: split a bill with a tip so that the shares add up to the exact total."""

bill_text = input().strip()
tip_percent = int(input())
people = int(input())

if people < 1:
    print("People must be at least 1")
else:
    bill_cents = round(float(bill_text) * 100)
    total_cents = (bill_cents * (100 + tip_percent) + 50) // 100
    base = total_cents // people
    extra = total_cents % people
    shares = []
    for index in range(people):
        if index < extra:
            shares.append(base + 1)
        else:
            shares.append(base)
    for index, cents in enumerate(shares, start=1):
        print(f"Person {index}: {cents // 100}.{cents % 100:02d}")
    print(f"Total: {total_cents // 100}.{total_cents % 100:02d}")
