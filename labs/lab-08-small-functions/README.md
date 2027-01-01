# Lab 08

Lesson 8 of the course 'Python Basics for Beginners'. About 7 minutes. Work in this folder; run the check from the playground root (the folder that holds `checks/`). Nothing here uses a network, a package or a real person's data: the fictional Copperleaf Bakery and every number are invented.

## Task

Starter file: `small_functions.py` (the file itself lists the exact lines to print).

1. Write the four functions; each does one job and returns a value.
2. Keep the `assert` line at the bottom: it is your first test and it runs when the file loads.
3. Raise `ValueError` for a discount outside 0 to 100.
4. Break it on purpose: Call `apply_discount(50, 101)` in a scratch file and read the error. Then change the `assert` to a wrong number and see it fail.
5. Check it: `python -m checks lab-08`.

## Expected result

The check prints `PASS lab-08`. A failing check names the first line or call that differs and gives a hint.

The reference answer is in `solutions/lab-08-small-functions/`: open it only after you pass, or after two honest tries.
