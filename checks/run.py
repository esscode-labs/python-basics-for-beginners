"""python -m checks lab-NN        check one lab (your files in labs/)
python -m checks all              check every lab
python -m checks capstone         score Project B (behaviour, robustness, style)
add --solutions to check the reference solutions instead of your files"""

import sys

from . import labs
from .lib import ROOT, Fail


def lab_dir(lab, solutions):
    base = ROOT / ("solutions" if solutions else "labs")
    for p in sorted(base.iterdir()):
        if p.is_dir() and p.name.startswith(lab + "-"):
            return p
    raise Fail(f"no folder for {lab} in {base.name}/", "check the lab number")


def run_one(lab, solutions):
    try:
        d = lab_dir(lab, solutions)
        labs.CHECKS[lab](d)
    except Fail as e:
        print(f"FAIL {lab}: {e}")
        if e.hint:
            print(f"     hint: {e.hint}")
        return False
    print(f"PASS {lab}")
    return True


def run_capstone(solutions):
    from . import capstone

    base = ROOT / ("solutions" if solutions else "labs")
    d = base / "lab-11-project-b"
    try:
        scores = capstone.score(d)
    except Fail as e:
        print(f"FAIL capstone: {e}")
        if e.hint:
            print(f"     hint: {e.hint}")
        return False
    print(capstone.format_scores(scores))
    ok = all(v == 100 for v in scores.values())
    print(
        "PASS capstone"
        if ok
        else f"FAIL capstone: lowest is {capstone.smallest_gap(scores)}"
    )
    return ok


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    solutions = "--solutions" in args
    args = [a for a in args if a != "--solutions"]
    if len(args) != 1 or (
        args[0] not in ("all", "capstone") and args[0] not in labs.CHECKS
    ):
        print(__doc__)
        return 2
    if args[0] == "capstone":
        return 0 if run_capstone(solutions) else 1
    names = list(labs.CHECKS) if args[0] == "all" else [args[0]]
    results = [run_one(n, solutions) for n in names]
    if len(names) > 1:
        print(f"{sum(results)} of {len(results)} passed")
    return 0 if all(results) else 1
