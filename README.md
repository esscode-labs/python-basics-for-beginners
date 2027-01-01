# Python Basics for Beginners: playground

For use with the course. Synthetic data and a fictional neighbourhood bakery (Copperleaf Bakery); nothing here is a real company, customer or price. Last reviewed: January 2027.

Practice repository for the course: twelve small labs and two small projects, all in plain Python with the standard library only. Every lab runs **offline**: no network, no package, no key. A checker script starts your program with scripted input, compares what it prints and gives a hint when it differs. pytest appears in this repository only to test the checker itself; the first `assert` you write is in lesson 8.

## Start in 3 steps

**GitHub Codespaces**
1. Click "Use this template", then "Open in a codespace".
2. Wait for the container to build.
3. In the terminal run `python -m checks all`. You should see 12 lines starting with FAIL: the labs are not done yet. That is the starting point.

**Local (Python 3.12 or newer)**
1. Clone the repository and open the folder in a terminal.
2. `python -m venv .venv`, activate it, then `pip install -r requirements.txt`.
3. Run `python -m checks all`.

## Not sure where to start?

Take the placement quiz at the start of the course (10 questions). 8 or more: jump to part 2 (`python-projects-and-tools`). 5 to 7: skim sections 1 and 2 and start at section 3. Below 5: start here. The thresholds are a first guess, not a promise.

## How it works

- `labs/lab-NN-slug/`: one folder per lesson with a README (English and Spanish) and the starter file. Commands run from this root folder.
- `solutions/`: the reference solutions. Open them only after you try.
- `data/menu.txt`: the sample menu. `labs/lab-09-stock-dictionary/menu.txt` is a byte-identical copy that a test guards.
- `checks/`: `python -m checks lab-03` prints PASS or FAIL with a hint. `python -m checks all` checks every lab. `python -m checks capstone` scores Project B on three dimensions (behaviour, robustness, style), each out of 100. Add `--solutions` to run the same on the reference solutions.
- `tests/`: `pytest -q` tests the repository itself: starters fail with a hint, solutions pass, the capstone gives 100/100/100 to the solution.

The rules the checks use (exact messages, edge hours, the readability checklist) are course rules that you can test; they are teaching choices, not standards.

## Labs

| Lab | Lesson | Folder | You write |
|---|---|---|---|
| 01 | 1 | `labs/lab-01-hello-and-venv/` | `hello.py` |
| 02 | 2 | `labs/lab-02-price-tags/` | `price_tags.py` |
| 03 | 3 | `labs/lab-03-receipt-line/` | `receipt.py` |
| 04 | 4 | `labs/lab-04-opening-hours/` | `opening_hours.py` |
| 05 | 5 | `labs/lab-05-count-the-rolls/` | `count_rolls.py` |
| 06 | 6 | `labs/lab-06-tip-splitter/` | `tip_splitter.py` |
| 07 | 7 | `labs/lab-07-project-a/` | `order_quiz.py` |
| 08 | 8 | `labs/lab-08-small-functions/` | `small_functions.py` |
| 09 | 9 | `labs/lab-09-stock-dictionary/` | `stock.py` |
| 10 | 10 | `labs/lab-10-read-the-traceback/` | `safe_numbers.py` |
| 11 | 11 | `labs/lab-11-project-b/` | `stock_counter.py` |
| 12 | 12 | `labs/lab-12-style-pass/` | `stock_counter.py` |
