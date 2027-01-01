# Lab 09

Lesson 9 of the course 'Python Basics for Beginners'. About 7 minutes. Work in this folder; run the check from the playground root (the folder that holds `checks/`). Nothing here uses a network, a package or a real person's data: the fictional Copperleaf Bakery and every number are invented.

## Task

Starter file: `stock.py` (the file itself lists the exact lines to print).

1. Write `parse_menu` with `splitlines()` and `rsplit(",", 1)`.
2. Write the stock functions with `stock.get(name, 0)`.
3. Use `set()` for the unique flavours. Run `python labs/lab-09-stock-dictionary/stock.py` to see your menu.
4. Break it on purpose: Read `stock["tart"]` for an item that is not there and read the KeyError. Then use `.get` instead.
5. Check it: `python -m checks lab-09`.

## Expected result

The check prints `PASS lab-09`. A failing check names the first line or call that differs and gives a hint.

The reference answer is in `solutions/lab-09-stock-dictionary/`: open it only after you pass, or after two honest tries.
