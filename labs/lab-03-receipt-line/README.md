# Lab 03

Lesson 3 of the course 'Python Basics for Beginners'. About 6 minutes. Work in this folder; run the check from the playground root (the folder that holds `checks/`). Nothing here uses a network, a package or a real person's data: the fictional Copperleaf Bakery and every number are invented.

## Task

Starter file: `receipt.py` (the file itself lists the exact lines to print).

1. Print the three questions, each on its own line, and read each answer with `input()`.
2. Refuse a quantity that is not a whole number with the message in the file.
3. Print the receipt line with an f-string and the format widths given in the file.
4. Break it on purpose: Type `four` as the quantity and run it without the check. Read the ValueError, then add the check back.
5. Check it: `python -m checks lab-03`.

## Expected result

The check prints `PASS lab-03`. A failing check names the first line or call that differs and gives a hint.

The reference answer is in `solutions/lab-03-receipt-line/`: open it only after you pass, or after two honest tries.
