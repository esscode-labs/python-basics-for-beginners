"""Helpers shared by the lab checks. Plain Python, standard library only.

A check never imports your file into its own process. It starts a fresh Python process (with a time limit, so an
endless loop becomes a hint instead of a frozen terminal), feeds it scripted input and compares what it printed.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TIMEOUT = 5


class Fail(Exception):
    def __init__(self, msg, hint=""):
        super().__init__(msg)
        self.hint = hint


def need(cond, msg, hint=""):
    if not cond:
        raise Fail(msg, hint)


def file(d, name):
    p = Path(d) / name
    need(
        p.is_file(),
        f"missing file {name}",
        f"create {name} in the lab folder (see the lab README)",
    )
    return p


def _env():
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    return env


def run_script(d, name, stdin=""):
    """Run d/name with scripted stdin. Returns (stdout, stderr, returncode)."""
    p = file(d, name)
    try:
        r = subprocess.run(
            [sys.executable, "-B", p.name],
            input=stdin,
            capture_output=True,
            text=True,
            timeout=TIMEOUT,
            cwd=str(p.parent),
            env=_env(),
        )
    except subprocess.TimeoutExpired:
        raise Fail(
            f"{name} did not finish in {TIMEOUT} seconds",
            "a loop may never end: check the condition that stops it, and that the input changes inside the loop",
        )
    return r.stdout, r.stderr, r.returncode


def last_error_line(stderr):
    lines = [ln for ln in stderr.strip().splitlines() if ln.strip()]
    return lines[-1] if lines else ""


def norm(text):
    return "\n".join(ln.rstrip() for ln in text.strip().splitlines())


def diff_lines(got_text, want_text):
    """Return a message for the first differing line, or '' when equal."""
    got = norm(got_text).splitlines()
    exp = norm(want_text).splitlines()
    for i in range(max(len(got), len(exp))):
        g = got[i] if i < len(got) else "(nothing)"
        e = exp[i] if i < len(exp) else "(nothing)"
        if g != e:
            return f"line {i + 1} should be {e!r} but is {g!r}"
    return ""


def expect_output(d, name, stdin, want, label, hint=""):
    out, err, rc = run_script(d, name, stdin)
    if rc != 0:
        raise Fail(
            f"{label}: the program stopped with an error: {last_error_line(err)}",
            "read the last line of the traceback, then the line number above it",
        )
    msg = diff_lines(out, want)
    if msg:
        raise Fail(
            f"{label}: {msg}", hint or "compare the two lines character by character"
        )


HARNESS = r"""
import importlib.util, json, sys
path, func, raw = sys.argv[1], sys.argv[2], sys.argv[3]
spec = importlib.util.spec_from_file_location("learner_module", path)
mod = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(mod)
except BaseException as e:
    print(json.dumps({"load_error": type(e).__name__ + ": " + str(e)}))
    raise SystemExit(0)
if not hasattr(mod, func):
    print(json.dumps({"missing": func}))
    raise SystemExit(0)
args = json.loads(raw)
try:
    result = getattr(mod, func)(*args)
    print(json.dumps({"result": result, "args": args}, default=lambda o: sorted(o) if isinstance(o, set) else str(o)))
except BaseException as e:
    print(json.dumps({"error": type(e).__name__ + ": " + str(e)}))
"""


def call(d, name, func, args):
    """Call func(*args) from d/name in a fresh process. Returns the decoded dict (result, args or error)."""
    p = file(d, name)
    try:
        r = subprocess.run(
            [sys.executable, "-B", "-c", HARNESS, str(p), func, json.dumps(args)],
            capture_output=True,
            text=True,
            timeout=TIMEOUT,
            cwd=str(p.parent),
            env=_env(),
        )
    except subprocess.TimeoutExpired:
        raise Fail(
            f"{func} did not finish in {TIMEOUT} seconds",
            "check that every loop has a way to stop",
        )
    try:
        out = json.loads(r.stdout.strip().splitlines()[-1])
    except (IndexError, json.JSONDecodeError):
        raise Fail(
            f"{name} printed something the check cannot read while calling {func}",
            last_error_line(r.stderr),
        )
    if "load_error" in out:
        raise Fail(
            f"{name} does not load: {out['load_error']}",
            "fix the error above and run the check again",
        )
    if "missing" in out:
        raise Fail(
            f"{name} has no function called {func}", f"define it with: def {func}(...):"
        )
    return out


def expect_calls(d, name, func, cases, hint=""):
    """cases: list of (args, want) or (args, want, args_after). want may be {"error": "ValueError"}."""
    for case in cases:
        args, want = case[0], case[1]
        out = call(d, name, func, args)
        label = f"{func}({', '.join(repr(a) for a in args)})"
        if isinstance(want, dict) and "error" in want:
            need(
                "error" in out and out["error"].startswith(want["error"]),
                f"{label} should raise {want['error']}",
                hint or f"use: raise {want['error']}('a clear message')",
            )
            continue
        need(
            "error" not in out,
            f"{label} stopped with {out.get('error')}",
            hint or "read the error and fix it",
        )
        need(
            out["result"] == json.loads(json.dumps(want)),
            f"{label} should give {want!r} but gave {out['result']!r}",
            hint or "print what your function returns and compare it with the expected value; check the return line",
        )
        if len(case) > 2:
            need(
                out["args"][0] == json.loads(json.dumps(case[2])),
                f"{label} should leave the first argument as {case[2]!r} but it is {out['args'][0]!r}",
                hint or "this function changes its argument in place",
            )


def kv(d, name):
    out = {}
    for ln in file(d, name).read_text(encoding="utf-8").splitlines():
        if ":" in ln and not ln.lstrip().startswith("#"):
            k, v = ln.split(":", 1)
            out[k.strip()] = v.strip()
    return out
