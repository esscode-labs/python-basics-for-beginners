"""Lab 4: is the bakery open? Mon-Sat 7 to 18, Sunday 8 to 14."""

days = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
day = input().strip().lower()
hour_text = input().strip()

if day not in days:
    print("Unknown day")
elif not hour_text.isdigit() or int(hour_text) > 23:
    print("Invalid hour")
else:
    hour = int(hour_text)
    if day == "sun":
        first, last = 8, 13
    else:
        first, last = 7, 17
    if hour < first or hour > last:
        print("Closed")
    elif hour == last:
        print("Closing soon")
    else:
        print("Open")
