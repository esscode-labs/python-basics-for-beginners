"""Project B scorer: three scores out of 100 for labs/lab-11-project-b/stock_counter.py.

behaviour   share of the hidden normal cases that print exactly the expected output (weight 60 of 100 in the plan)
robustness  share of the bad-input cases that print exactly the expected output (weight 25)
style       share of the readability checklist that holds (weight 15), see STYLE_ITEMS

The cases below are the hidden cases: the lab README shows only a few of them. They are course rules, not a standard.
"""

import ast

from .lib import Fail, diff_lines, file, run_script

Q_ERR = "Error: quantity must be a whole number above zero"

BEHAVIOUR = [
    (
        "add croissant 12\nadd baguette 5\nreport\nquit\n",
        "Added 12 croissant. Now 12.\nAdded 5 baguette. Now 5.\nbaguette: 5\ncroissant: 12\nTotal: 17\nBye.",
    ),
    (
        "add Croissant 3\nadd croissant 4\nreport\nquit\n",
        "Added 3 croissant. Now 3.\nAdded 4 croissant. Now 7.\ncroissant: 7\nTotal: 7\nBye.",
    ),
    (
        "add bun 10\nremove bun 4\nreport\nquit\n",
        "Added 10 bun. Now 10.\nRemoved 4 bun. Now 6.\nbun: 6\nTotal: 6\nBye.",
    ),
    (
        "add bun 2\nremove bun 2\nreport\nquit\n",
        "Added 2 bun. Now 2.\nRemoved 2 bun. Now 0.\nStock is empty.\nBye.",
    ),
    ("report\nquit\n", "Stock is empty.\nBye."),
    ("add tart 1\nreport\n", "Added 1 tart. Now 1.\ntart: 1\nTotal: 1"),
    ("add a 1\nquit\nadd b 2\nreport\n", "Added 1 a. Now 1.\nBye."),
    (
        "\nADD scone 2\n   \nREPORT\nquit\n",
        "Added 2 scone. Now 2.\nscone: 2\nTotal: 2\nBye.",
    ),
]

ROBUSTNESS = [
    ("sell bun 1\nquit\n", 'Error: unknown command "sell"\nBye.'),
    ("add bun\nquit\n", "Error: usage: add <name> <quantity>\nBye."),
    ("add bun lots\nquit\n", Q_ERR + "\nBye."),
    ("add bun 0\nquit\n", Q_ERR + "\nBye."),
    ("add bun -3\nquit\n", Q_ERR + "\nBye."),
    (
        "add bun 3\nremove bun 5\nreport\nquit\n",
        "Added 3 bun. Now 3.\nError: not enough bun (have 3, asked 5)\nbun: 3\nTotal: 3\nBye.",
    ),
    ("remove cake 1\nquit\n", "Error: unknown item cake\nBye."),
    ("remove\nquit\n", "Error: usage: remove <name> <quantity>\nBye."),
    ("add bun 2.5\nquit\n", Q_ERR + "\nBye."),
    ("add sourdough loaf 3\nquit\n", "Error: usage: add <name> <quantity>\nBye."),
]

NAME = "stock_counter.py"


def run_cases(d, cases):
    """Return (passed, total, first_failure_message)."""
    passed = 0
    first = ""
    for stdin, want in cases:
        out, err, rc = run_script(d, NAME, stdin)
        msg = ""
        if rc != 0:
            msg = f"input {stdin!r} stopped the program with an error"
        else:
            msg = diff_lines(out, want)
            if msg:
                msg = f"input {stdin!r}: {msg}"
        if msg:
            first = first or msg
        else:
            passed += 1
    return passed, len(cases), first


def _names(tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            yield node.id
        elif isinstance(node, (ast.FunctionDef,)):
            yield node.name
        elif isinstance(node, ast.arg):
            yield node.arg


def style_items(source):
    """Return a list of (description, weight, ok) for the readability checklist."""
    try:
        tree = ast.parse(source)
    except SyntaxError as e:
        raise Fail(
            f"{NAME} has a syntax error on line {e.lineno}",
            "fix the syntax and run the check again",
        )
    funcs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
    long_funcs = [f.name for f in funcs if (f.end_lineno - f.lineno + 1) > 25]
    short_names = [n for n in _names(tree) if len(n) < 2 and n != "_"]
    guard = any(
        isinstance(n, ast.If)
        and "__name__" in ast.dump(n.test)
        and "__main__" in ast.dump(n.test)
        for n in tree.body
    )
    lines = source.splitlines()
    return [
        ("a docstring at the top of the file", 3, ast.get_docstring(tree) is not None),
        ("names longer than one letter", 3, not short_names),
        (
            "a docstring in every function",
            3,
            bool(funcs) and all(ast.get_docstring(f) for f in funcs),
        ),
        (
            "at least 3 functions, none longer than 25 lines",
            2,
            len(funcs) >= 3 and not long_funcs,
        ),
        ('the start guarded by if __name__ == "__main__":', 2, guard),
        ("no line longer than 100 characters", 2, all(len(ln) <= 100 for ln in lines)),
    ]


def style_score(d, name=NAME):
    source = file(d, name).read_text(encoding="utf-8")
    items = style_items(source)
    total = sum(w for _, w, _ in items)
    got = sum(w for _, w, ok in items if ok)
    missing = [desc for desc, _, ok in items if not ok]
    return round(100 * got / total), missing


def score(d):
    file(d, NAME)
    b_pass, b_total, b_first = run_cases(d, BEHAVIOUR)
    r_pass, r_total, r_first = run_cases(d, ROBUSTNESS)
    s, missing = style_score(d)
    score.notes = {
        "behaviour": b_first,
        "robustness": r_first,
        "style": "; ".join(missing),
    }
    return {
        "behaviour": round(100 * b_pass / b_total),
        "robustness": round(100 * r_pass / r_total),
        "style": s,
    }


score.notes = {}


def format_scores(s):
    return f"behaviour {s['behaviour']}/100, robustness {s['robustness']}/100, style {s['style']}/100"


def smallest_gap(s):
    k = min(s, key=lambda key: s[key])
    note = score.notes.get(k, "")
    return f"{k} ({note})" if note else k
