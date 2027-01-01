"""Every starter fails with a hint, every reference solution passes, and the runner and scorer behave."""

import pytest
from checks import capstone, labs
from checks.lib import ROOT
from checks.run import main

LABS = sorted(labs.CHECKS)


def test_twelve_labs():
    assert LABS == [f"lab-{n:02d}" for n in range(1, 13)]


@pytest.mark.parametrize("lab", LABS)
def test_starter_fails_with_a_hint(lab, capsys):
    assert main([lab]) == 1
    out = capsys.readouterr().out
    assert f"FAIL {lab}:" in out and "hint:" in out


@pytest.mark.parametrize("lab", LABS)
def test_solution_passes(lab, capsys):
    assert main([lab, "--solutions"]) == 0
    assert f"PASS {lab}" in capsys.readouterr().out


def test_all_starters_zero_pass_all_solutions_pass(capsys):
    assert main(["all"]) == 1
    assert "0 of 12 passed" in capsys.readouterr().out
    assert main(["all", "--solutions"]) == 0
    assert "12 of 12 passed" in capsys.readouterr().out


def test_unknown_lab_prints_usage(capsys):
    assert main(["lab-99"]) == 2
    assert "python -m checks" in capsys.readouterr().out


def test_capstone_scores_the_solution_100_100_100(capsys):
    assert main(["capstone", "--solutions"]) == 0
    out = capsys.readouterr().out
    assert "behaviour 100/100, robustness 100/100, style 100/100" in out
    s = capstone.score(ROOT / "solutions" / "lab-11-project-b")
    assert s == {"behaviour": 100, "robustness": 100, "style": 100}


def test_capstone_starter_is_not_100(capsys):
    assert main(["capstone"]) == 1
    assert "FAIL capstone" in capsys.readouterr().out


def test_messy_starter_behaves_but_has_no_style():
    d = ROOT / "labs" / "lab-12-style-pass"
    s = capstone.score(d.parent / "lab-11-project-b")
    assert s["behaviour"] == 0
    b, total, _ = capstone.run_cases(d, capstone.BEHAVIOUR)
    r, rtotal, _ = capstone.run_cases(d, capstone.ROBUSTNESS)
    assert (b, r) == (total, rtotal)
    assert capstone.style_score(d)[0] < 50


def test_endless_loop_becomes_a_hint(tmp_path, monkeypatch):
    from checks import lib

    (tmp_path / "loop.py").write_text("while True:\n    pass\n", encoding="utf-8")
    monkeypatch.setattr(lib, "TIMEOUT", 1)
    with pytest.raises(lib.Fail) as e:
        lib.run_script(tmp_path, "loop.py")
    assert "did not finish" in str(e.value)
