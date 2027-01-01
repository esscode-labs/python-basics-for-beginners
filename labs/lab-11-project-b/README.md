# Lab 11

Lesson 11 of the course 'Python Basics for Beginners'. About 6 minutes. Work in this folder; run the check from the playground root (the folder that holds `checks/`). Nothing here uses a network, a package or a real person's data: the fictional Copperleaf Bakery and every number are invented.

## Task

Starter file: `stock_counter.py` (the file itself lists the exact lines to print).

1. Read the command list below, then build the counter in small steps.
2. Commands: `add <name> <quantity>`, `remove <name> <quantity>`, `report`, `quit`. Names are stored in lowercase.
3. Refuse bad input with an `Error: ...` line and keep going. Run `python -m checks lab-11`, then `python -m checks capstone`.
4. Break it on purpose: Type `add bun lots` and `remove cake 1` on purpose and make sure the program never crashes.
5. Check it: `python -m checks lab-11`.

## Messages

- `add croissant 12` prints `Added 12 croissant. Now 12.`
- `remove croissant 5` prints `Removed 5 croissant. Now 7.` An item that reaches 0 is removed from the stock.
- `report` prints one `name: quantity` line per item, sorted by name, then `Total: N`; an empty stock prints `Stock is empty.`
- `quit` prints `Bye.` and stops; the end of the input also stops it, without a message. Blank lines are ignored.
- Errors: `Error: unknown command "sell"`, `Error: usage: add <name> <quantity>`, `Error: quantity must be a whole number above zero`, `Error: unknown item cake`, `Error: not enough bun (have 3, asked 5)`.

The check uses more cases than the ones listed here. Think of your own before you run it.

## Expected result

The check prints `PASS lab-11`. A failing check names the first line or call that differs and gives a hint.

The reference answer is in `solutions/lab-11-project-b/`: open it only after you pass, or after two honest tries.
