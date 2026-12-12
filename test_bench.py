"""Tests for bench.py's rules on resuming a run: raising its time limit, and setting
whole question x condition cells aside with `clear`. Run: python3 -m pytest test_bench.py"""
import csv
import json
import types

import pytest

import bench

COLS = ["experiment", "model", "question", "condition", "rep", "exit_code", "status"]


def make_run(tmp_path, rows, timeout_s=1350):
    out = tmp_path / "run"
    for q, c, rep, code in rows:
        d = out / q / c
        d.mkdir(parents=True, exist_ok=True)
        for ext in ("jsonl", "stderr", "md"):
            (d / f"rep_{rep}.{ext}").write_text(f"{q} {c} {rep}\n")
    with open(out / "results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        for q, c, rep, code in rows:
            w.writerow({"experiment": "hard-v1", "model": "m", "question": q, "condition": c,
                        "rep": rep, "exit_code": code, "status": "ok" if code == "0" else "failed"})
    (out / "run.json").write_text(json.dumps({"experiment": {"timeout_s": timeout_s, "tool_budget": 60}}))
    return out


def exp(timeout_s):
    return types.SimpleNamespace(timeout_s=timeout_s, tool_budget=60, questions=[])


ROWS = [("H-5", "with-mcp", "001", "124"), ("H-5", "with-mcp", "002", "0"),
        ("H-5", "no-mcp", "001", "0"), ("H-7", "with-mcp", "001", "0")]


def test_timed_out_lists_replicates_stopped_at_the_limit(tmp_path):
    assert bench.timed_out(make_run(tmp_path, ROWS)) == [("H-5", "with-mcp", "001")]


def test_a_raised_limit_is_not_a_changed_setting(tmp_path):
    out = make_run(tmp_path, ROWS)
    assert bench.raised_timeout(out, exp(7200)) == 1350
    assert bench.changed_settings(out, exp(7200)) == []


def test_a_lowered_limit_still_is(tmp_path):
    out = make_run(tmp_path, ROWS)
    assert bench.raised_timeout(out, exp(900)) is None
    assert bench.changed_settings(out, exp(900)) == ["timeout_s"]


def test_clear_sets_whole_cells_aside_and_keeps_everything(tmp_path):
    out = make_run(tmp_path, ROWS)
    dest = bench.clear_cells(out, ["H-5/with-mcp"], stamp="T")
    assert dest == out / "cleared" / "T"
    assert not list((out / "H-5" / "with-mcp").glob("rep_*"))
    assert sorted(p.name for p in (dest / "H-5" / "with-mcp").iterdir()) == [
        f"rep_{r}.{e}" for r in ("001", "002") for e in ("jsonl", "md", "stderr")]
    with open(out / "results.csv", newline="") as f:
        left = [(r["question"], r["condition"]) for r in csv.DictReader(f)]
    assert left == [("H-5", "no-mcp"), ("H-7", "with-mcp")]
    with open(dest / "results.csv", newline="") as f:
        assert len(list(csv.DictReader(f))) == 4
    assert bench.timed_out(out) == []          # now the limit may be raised
    assert (out / "H-5" / "no-mcp" / "rep_001.jsonl").exists()


def test_clear_refuses_an_unknown_cell(tmp_path):
    out = make_run(tmp_path, ROWS)
    with pytest.raises(SystemExit):
        bench.clear_cells(out, ["H-9/with-mcp"], stamp="T")
    assert not (out / "cleared").exists()
