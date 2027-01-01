# Lab 10

Lesson 10 of the course 'Python Basics for Beginners'. About 7 minutes. Work in this folder; run the check from the playground root (the folder that holds `checks/`). Nothing here uses a network, a package or a real person's data: the fictional Copperleaf Bakery and every number are invented.

## Task

Starter file: `safe_numbers.py` (the file itself lists the exact lines to print).

1. Read the traceback below and fill `traceback-notes.txt` (the error name and the line number of the failing line).
2. Write the three functions with `try` / `except`, catching only the error you expect.
3. Raise `ValueError` with the exact message from the file.
4. Break it on purpose: Replace `except ValueError` with a bare `except:` and feed it `Ctrl+C` in a scratch file. See why a catch-all is a bad habit, then undo it.
5. Check it: `python -m checks lab-10`.

## The traceback

```
Traceback (most recent call last):
  File "shift_report.py", line 14, in <module>
    print(first_two(trays))
  File "shift_report.py", line 8, in first_two
    return trays[0] + trays[1]
IndexError: list index out of range
```

## Expected result

The check prints `PASS lab-10`. A failing check names the first line or call that differs and gives a hint.

The reference answer is in `solutions/lab-10-read-the-traceback/`: open it only after you pass, or after two honest tries.
