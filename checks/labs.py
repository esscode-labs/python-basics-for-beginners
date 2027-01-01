"""The lab checks. Each `check_NN(d)` gets the lab folder (under labs/ or solutions/) and raises Fail(message, hint).

Scripts are run with scripted input and their printed output is compared; functions are called in a fresh process.
The expected values are course examples written by hand; they are not produced by the solutions.
"""

from . import capstone
from .lib import Fail, expect_calls, expect_output, file, kv, need, run_script


def check_01(d):
    want = "Copperleaf Bakery\nPython is ready\nPython 3.12 or newer: True\nRolls in 3 boxes of 4: 12"
    expect_output(
        d,
        "hello.py",
        "",
        want,
        "hello.py",
        "print three lines, then import sys and compare sys.version_info",
    )
    src = file(d, "hello.py").read_text(encoding="utf-8")
    need(
        "3 * 4" in src or "4 * 3" in src or "3*4" in src,
        "the last line must calculate 3 * 4, not type 12",
        "let Python do the sum",
    )


def check_02(d):
    want = (
        "Item: croissant\nTypes: str int float bool\nTotal: 14.0\nNext order number: 13"
    )
    expect_output(
        d,
        "price_tags.py",
        "",
        want,
        "price_tags.py",
        "use type(value).__name__ and int(order_text) + 1",
    )


def check_03(d):
    head = "Item name?\nQuantity?\nUnit price?\n"
    cases = [
        ("croissant\n4\n3.5\n", head + "croissant     4 x   3.50 =    14.00"),
        ("baguette\n12\n3\n", head + "baguette     12 x   3.00 =    36.00"),
        ("sourdough\n1\n7\n", head + "sourdough     1 x   7.00 =     7.00"),
        ("croissant\nfour\n3.5\n", head + "Quantity must be a whole number"),
    ]
    for stdin, want in cases:
        expect_output(
            d,
            "receipt.py",
            stdin,
            want,
            f"input {stdin!r}",
            "use an f-string with {name:<12}{quantity:>3} x {price:>6.2f} = {total:>8.2f}",
        )


def check_04(d):
    cases = [
        ("mon\n9\n", "Open"),
        ("mon\n7\n", "Open"),
        ("mon\n6\n", "Closed"),
        ("sat\n17\n", "Closing soon"),
        ("sat\n18\n", "Closed"),
        ("sun\n7\n", "Closed"),
        ("sun\n8\n", "Open"),
        ("sun\n13\n", "Closing soon"),
        ("sun\n14\n", "Closed"),
        ("funday\n9\n", "Unknown day"),
        ("mon\n25\n", "Invalid hour"),
        ("mon\nnoon\n", "Invalid hour"),
    ]
    for stdin, want in cases:
        expect_output(
            d,
            "opening_hours.py",
            stdin,
            want,
            f"input {stdin!r}",
            "check the boundary hours 7, 17, 8 and 13 with <= and >=",
        )


def check_05(d):
    want = "Tray 1: 6 rolls\nTray 2: 6 rolls\nTray 3: 6 rolls\nTotal from trays: 18\nExtra rolls: 7\nGrand total: 25"
    expect_output(
        d,
        "count_rolls.py",
        "3\n4\n3\ndone\n",
        want,
        "3 trays, extras 4 and 3",
        "range(1, trays + 1) starts at 1",
    )
    want = "Total from trays: 0\nExtra rolls: 0\nGrand total: 0"
    expect_output(
        d,
        "count_rolls.py",
        "0\ndone\n",
        want,
        "0 trays, no extras",
        "range(1, 1) gives nothing, which is fine",
    )
    want = "Tray 1: 6 rolls\nTotal from trays: 6\nExtra rolls: 15\nGrand total: 21"
    expect_output(
        d,
        "count_rolls.py",
        "1\n5\n10\ndone\n",
        want,
        "1 tray, extras 5 and 10",
        "read the next line inside the while loop",
    )


def check_06(d):
    cases = [
        (
            "50.00\n18\n3\n",
            "Person 1: 19.67\nPerson 2: 19.67\nPerson 3: 19.66\nTotal: 59.00",
        ),
        (
            "84.50\n20\n3\n",
            "Person 1: 33.80\nPerson 2: 33.80\nPerson 3: 33.80\nTotal: 101.40",
        ),
        (
            "10.00\n0\n4\n",
            "Person 1: 2.50\nPerson 2: 2.50\nPerson 3: 2.50\nPerson 4: 2.50\nTotal: 10.00",
        ),
        ("20.01\n0\n2\n", "Person 1: 10.01\nPerson 2: 10.00\nTotal: 20.01"),
        ("40.00\n15\n1\n", "Person 1: 46.00\nTotal: 46.00"),
        ("40.00\n15\n0\n", "People must be at least 1"),
    ]
    for stdin, want in cases:
        expect_output(
            d,
            "tip_splitter.py",
            stdin,
            want,
            f"input {stdin!r}",
            "work in whole cents, give the left-over cents to the first people",
        )


def check_07(d):
    head = "Copperleaf order quiz\n"
    q = [
        "Question 1 of 5: How many rolls are in 3 trays of 6?",
        "Question 2 of 5: A loaf costs 7 and you buy 2. What is the total?",
        "Question 3 of 5: What is the opposite of open?",
        "Question 4 of 5: The bakery opens at 7. How many hours until 9?",
        "Question 5 of 5: Which item is a long French loaf?",
    ]
    right = ["18", "14", "closed", "2", "baguette"]
    perfect = (
        head
        + "\n".join(f"{q[i]}\nCorrect!" for i in range(5))
        + "\nScore: 5 of 5\nPerfect shift!"
    )
    expect_output(
        d,
        "order_quiz.py",
        "\n".join(right) + "\n",
        perfect,
        "all answers right",
        "print the question, read one answer, compare",
    )
    mixed_in = ["18", "15", "CLOSED ", "3", "baguette"]
    mixed = (
        head
        + f"{q[0]}\nCorrect!\n{q[1]}\nNot quite. The answer is 14.\n{q[2]}\nCorrect!\n"
        + f"{q[3]}\nNot quite. The answer is 2.\n{q[4]}\nCorrect!\nScore: 3 of 5\nGood work."
    )
    expect_output(
        d,
        "order_quiz.py",
        "\n".join(mixed_in) + "\n",
        mixed,
        "3 right, with capitals and spaces",
        "use .strip().lower() on the reply",
    )
    blank_in = ["", "", "", "", ""]
    blank = (
        head
        + "\n".join(f"{q[i]}\nNot quite. The answer is {right[i]}." for i in range(5))
        + "\nScore: 0 of 5\nKeep practising."
    )
    expect_output(
        d,
        "order_quiz.py",
        "\n".join(blank_in) + "\n",
        blank,
        "five blank answers",
        "a blank reply is simply wrong",
    )


def check_08(d):
    expect_calls(
        d,
        "small_functions.py",
        "line_total",
        [([3.5, 4], 14.0), ([2.1, 3], 6.3), ([3.0, 0], 0.0)],
    )
    expect_calls(
        d,
        "small_functions.py",
        "apply_discount",
        [
            ([100.0, 10], 90.0),
            ([20.0, 50], 10.0),
            ([50.0, 0], 50.0),
            ([50.0, 101], {"error": "ValueError"}),
            ([50.0, -1], {"error": "ValueError"}),
        ],
    )
    expect_calls(
        d,
        "small_functions.py",
        "is_open",
        [
            (["mon", 7], True),
            (["mon", 6], False),
            (["sat", 17], True),
            (["sat", 18], False),
            (["sun", 8], True),
            (["sun", 14], False),
        ],
    )
    expect_calls(
        d,
        "small_functions.py",
        "split_evenly",
        [
            ([5900, 3], [1967, 1967, 1966]),
            ([1000, 4], [250, 250, 250, 250]),
            ([2001, 2], [1001, 1000]),
            ([5, 1], [5]),
        ],
        "return a list, and make the shares add up to the cents you started with",
    )
    out, err, rc = run_script(d, "small_functions.py")
    need(
        rc == 0,
        "small_functions.py fails when it runs",
        "the assert at the bottom must pass: run python small_functions.py",
    )


MENU = "croissant,3.50\nsourdough loaf,7.00\n\ncinnamon roll,4.25\n"


def check_09(d):
    expect_calls(
        d,
        "stock.py",
        "parse_menu",
        [
            ([MENU], {"croissant": 3.5, "sourdough loaf": 7.0, "cinnamon roll": 4.25}),
            ([""], {}),
        ],
    )
    expect_calls(
        d,
        "stock.py",
        "add_stock",
        [
            ([{}, "bun", 5], {"bun": 5}, {"bun": 5}),
            ([{"bun": 5}, "bun", 3], {"bun": 8}, {"bun": 8}),
            ([{"bun": 5}, "tart", 2], {"bun": 5, "tart": 2}, {"bun": 5, "tart": 2}),
        ],
    )
    expect_calls(
        d,
        "stock.py",
        "remove_stock",
        [
            ([{"bun": 5}, "bun", 3], True, {"bun": 2}),
            ([{"bun": 5}, "bun", 6], False, {"bun": 5}),
            ([{"bun": 5}, "tart", 1], False, {"bun": 5}),
            ([{"bun": 5}, "bun", 5], True, {"bun": 0}),
        ],
        "return False and leave the dictionary alone when the item is unknown or there is not enough",
    )
    expect_calls(
        d,
        "stock.py",
        "low_stock",
        [
            ([{"bun": 2, "tart": 9, "cake": 0}, 3], ["bun", "cake"]),
            ([{"bun": 3}, 3], []),
            ([{}, 5], []),
        ],
    )
    expect_calls(
        d,
        "stock.py",
        "unique_flavours",
        [
            ([["plain", "seed", "plain", "rye", "seed"]], ["plain", "rye", "seed"]),
            ([[]], []),
        ],
    )


def check_10(d):
    expect_calls(
        d,
        "safe_numbers.py",
        "parse_quantity",
        [
            (["4"], 4),
            (["12"], 12),
            (["lots"], {"error": "ValueError"}),
            (["0"], {"error": "ValueError"}),
            (["-2"], {"error": "ValueError"}),
            (["2.5"], {"error": "ValueError"}),
        ],
        "catch the error from int() and raise your own ValueError with a clear message",
    )
    out = None
    for text in ("lots", "0"):
        from .lib import call

        out = call(d, "safe_numbers.py", "parse_quantity", [text])
        need(
            "whole number" in out.get("error", ""),
            "the error message should say that the quantity must be a whole number above zero",
            "raise ValueError('quantity must be a whole number above zero')",
        )
    expect_calls(
        d,
        "safe_numbers.py",
        "safe_average",
        [([[2, 4, 6]], 4.0), ([[1, 2]], 1.5), ([[]], None)],
        "catch ZeroDivisionError and return None",
    )
    menu = {"croissant": 3.5}
    expect_calls(
        d,
        "safe_numbers.py",
        "price_of",
        [([menu, "croissant"], 3.5), ([menu, "bagel"], None)],
        "catch KeyError and return None",
    )
    notes = kv(d, "traceback-notes.txt")
    need(
        notes.get("error_type") == "IndexError",
        "error_type in traceback-notes.txt is not right yet",
        "the last line of the traceback names the error type",
    )
    need(
        notes.get("line") == "8",
        "line in traceback-notes.txt is not right yet",
        "use the line number of the LAST File line, the one where it failed",
    )


def _stock_cases(d, cases, name):
    passed, total, first = capstone.run_cases(d, cases)
    if passed < total:
        raise Fail(
            f"{name}: {total - passed} of {total} cases fail; first: {first}",
            "read the lab README for the exact messages",
        )


def check_11(d):
    file(d, capstone.NAME)
    _stock_cases(d, capstone.BEHAVIOUR, "normal cases")
    _stock_cases(d, capstone.ROBUSTNESS, "bad-input cases")


def check_12(d):
    file(d, capstone.NAME)
    _stock_cases(d, capstone.BEHAVIOUR, "behaviour (the program must still work)")
    _stock_cases(d, capstone.ROBUSTNESS, "bad input (the program must still refuse it)")
    s, missing = capstone.style_score(d)
    if s < 100:
        raise Fail(
            f"style score is {s}/100; missing: " + "; ".join(missing),
            "fix one item at a time and run the check after each",
        )


CHECKS = {
    "lab-01": check_01,
    "lab-02": check_02,
    "lab-03": check_03,
    "lab-04": check_04,
    "lab-05": check_05,
    "lab-06": check_06,
    "lab-07": check_07,
    "lab-08": check_08,
    "lab-09": check_09,
    "lab-10": check_10,
    "lab-11": check_11,
    "lab-12": check_12,
}
