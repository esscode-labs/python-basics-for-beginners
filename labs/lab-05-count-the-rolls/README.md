# Lab 05

Lesson 5 of the course 'Python Basics for Beginners'. About 6 minutes. Work in this folder; run the check from the playground root (the folder that holds `checks/`). Nothing here uses a network, a package or a real person's data: the fictional Copperleaf Bakery and every number are invented.

## Task

Starter file: `count_rolls.py` (the file itself lists the exact lines to print).

1. Read the number of trays and loop with `for number in range(1, trays + 1)`.
2. Read the extra numbers with a `while` loop that stops at the line `done`.
3. Print the three totals.
4. Break it on purpose: Remove the line that reads the next number inside the `while` loop and run it. The check stops it after 5 seconds and tells you why. Put the line back.
5. Check it: `python -m checks lab-05`.

## Expected result

The check prints `PASS lab-05`. A failing check names the first line or call that differs and gives a hint.

The reference answer is in `solutions/lab-05-count-the-rolls/`: open it only after you pass, or after two honest tries.
