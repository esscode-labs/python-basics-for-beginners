# Lab 12

Lesson 12 of the course 'Python Basics for Beginners'. About 6 minutes. Work in this folder; run the check from the playground root (the folder that holds `checks/`). Nothing here uses a network, a package or a real person's data: the fictional Copperleaf Bakery and every number are invented.

## Task

Starter file: `stock_counter.py` (the file itself lists the exact lines to print).

1. The file works but is hard to read. Do not change what it prints.
2. Fix one item of the checklist at a time: docstrings, names, short functions, the `__main__` guard, line length.
3. Run `python -m checks lab-12` after every change; the behaviour cases must keep passing.
4. Break it on purpose: Rename one variable and forget to rename it everywhere. Read the NameError, then fix it.
5. Check it: `python -m checks lab-12`.

## The checklist

1. A docstring at the top of the file.
2. No one-letter names.
3. A docstring in every function.
4. At least 3 functions, none longer than 25 lines.
5. The start guarded by `if __name__ == "__main__":`.
6. No line longer than 100 characters.

## Expected result

The check prints `PASS lab-12`. A failing check names the first line or call that differs and gives a hint.

The reference answer is in `solutions/lab-12-style-pass/`: open it only after you pass, or after two honest tries.
