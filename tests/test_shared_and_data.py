"""Drift guards: shared files are byte-identical copies, and the folders stay clean and complete."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_menu_copies_are_byte_identical():
    original = (ROOT / "data" / "menu.txt").read_bytes()
    for base in ("labs", "solutions"):
        copy = ROOT / base / "lab-09-stock-dictionary" / "menu.txt"
        assert copy.read_bytes() == original, copy


def test_project_b_and_style_solutions_are_identical():
    a = (ROOT / "solutions" / "lab-11-project-b" / "stock_counter.py").read_bytes()
    b = (ROOT / "solutions" / "lab-12-style-pass" / "stock_counter.py").read_bytes()
    assert a == b


def test_no_real_addresses_or_pyc_or_logs_or_key_shapes():
    ip = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")
    ok = re.compile(r"^(?:192\.0\.2\.\d+|127\.0\.0\.1|0\.0\.0\.0)$")
    longhex = re.compile(r"\b[0-9a-f]{40,}\b")
    for p in ROOT.rglob("*"):
        if not p.is_file() or "__pycache__" in p.parts or ".pytest_cache" in p.parts:
            continue
        assert p.suffix != ".pyc", p
        assert p.suffix != ".log", p
        if p.name == "README.es.md":
            continue
        if p.suffix in {".json", ".md", ".py", ".txt", ".yml", ".yaml", ""}:
            t = p.read_text(encoding="utf-8", errors="replace")
            for m in ip.finditer(t):
                assert ok.match(m.group(0)), (p, m.group(0))
            assert not longhex.search(t), p
            assert ("s" + "k-") not in t.replace("task-", ""), p


def test_every_lab_has_both_readmes_and_a_solution_folder():
    labs = sorted(p.name for p in (ROOT / "labs").iterdir() if p.is_dir())
    sols = sorted(p.name for p in (ROOT / "solutions").iterdir() if p.is_dir())
    assert labs == sols and len(labs) == 12
    for name in labs:
        assert (ROOT / "labs" / name / "README.md").is_file(), name
        assert (ROOT / "labs" / name / "README.es.md").is_file(), name


def test_root_readmes_exist_and_solutions_have_no_readme():
    assert (ROOT / "README.md").is_file() and (ROOT / "README.es.md").is_file()
    assert not list((ROOT / "solutions").rglob("README*"))


def test_standard_library_only():
    banned = re.compile(
        r"^\s*(?:import|from)\s+(?:requests|numpy|pandas|django|flask|urllib|socket|http)\b",
        re.M,
    )
    for folder in ("labs", "solutions", "checks"):
        for p in (ROOT / folder).rglob("*.py"):
            assert not banned.search(p.read_text(encoding="utf-8")), p
