"""run_replicate's handling of a hosted provider's HTTP 5xx: discard the attempt,
wait 1, 2, 4 ... minutes, retry; stop the run once the last wait has not helped.
And every discarded attempt is kept under discarded/ for debugging."""
import json
import types

import pytest

import bench


def _stream(err=None, mcp_tools=()):
    system = {"role": "system", "content": "",
              "toolsAdded": [{"name": f"mcp__legumista__{t}"} for t in mcp_tools]}
    msg = {"role": "assistant", "content": [{"type": "text", "text": "FINAL ANSWER: x"}],
           "stopReason": "stop"}
    if err:
        msg = {"role": "assistant", "content": [], "stopReason": "error", "errorMessage": err}
    events = [{"type": "session", "version": 3, "id": "x"},
              {"type": "message_start", "message": system},
              {"type": "message_end", "message": msg}]
    return "".join(json.dumps(e, separators=(",", ":")) + "\n" for e in events)


@pytest.fixture
def rig(monkeypatch, tmp_path):
    """run_replicate with the VM replaced: each attempt's pi stream comes from `plan`."""
    state = {"plan": [], "sleeps": [], "vms": 0}

    def fake_watch(stage, backend, exp):
        state["vms"] += 1
        (stage / "rep.jsonl").write_text(state["plan"].pop(0))
        (stage / "DONE").write_text("0")
        return bench.DONE

    monkeypatch.setattr(bench, "wait_kvm", lambda *a, **k: True)
    monkeypatch.setattr(bench, "msb_create_cmd", lambda *a, **k: [])
    monkeypatch.setattr(bench, "create_vm", lambda *a, **k: True)
    monkeypatch.setattr(bench, "watch", fake_watch)
    monkeypatch.setattr(bench.Sandboxes, "remove", staticmethod(lambda: None))
    monkeypatch.setattr(bench.time, "sleep", lambda s: state["sleeps"].append(s))
    monkeypatch.setattr(bench, "log", lambda m: None)
    monkeypatch.setattr(bench, "warn", lambda m: None)

    def run(retry_server_errors=True, with_mcp=False):
        backend = types.SimpleNamespace(retry_server_errors=retry_server_errors,
                                        before_replicate=lambda: None, secret=lambda: None)
        exp = types.SimpleNamespace(retries=3, timeout_s=60)
        return bench.run_replicate(exp, backend, tmp_path, with_mcp, "q", tmp_path / "stage",
                                   "t", tmp_path / "discarded" / "Q-1" / "with-mcp", "rep_001")
    state["run"] = run
    return state


E502 = '502: {"message":"Provider returned error","code":502}'


def test_an_outage_is_waited_out_with_growing_pauses_and_costs_no_attempt(rig, tmp_path):
    rig["plan"] = [_stream(E502)] * 3 + [_stream()]
    rc, _dur, attempts = rig["run"]()
    assert (rc, attempts) == (0, 1)
    assert rig["sleeps"] == [60, 120, 240]
    assert rig["vms"] == 4
    assert "FINAL ANSWER" in (tmp_path / "stage" / "rep.jsonl").read_text()   # the kept run


def test_the_run_stops_when_the_last_wait_has_not_helped(rig, tmp_path):
    rig["plan"] = [_stream(E502)] * (len(bench.SERVER_ERROR_WAITS_MIN) + 1)
    with pytest.raises(SystemExit):
        rig["run"]()
    assert rig["sleeps"] == [60 * m for m in bench.SERVER_ERROR_WAITS_MIN]
    assert not (tmp_path / "stage").exists()      # nothing left to be recorded


def test_a_local_server_keeps_a_5xx_as_data(rig):
    rig["plan"] = [_stream(E502)]
    rc, _dur, attempts = rig["run"](retry_server_errors=False)
    assert (rc, attempts) == (0, 1)
    assert rig["sleeps"] == []


def test_only_openrouter_retries_server_errors():
    assert bench.OpenRouter.retry_server_errors is True
    assert bench.LlamaCpp.retry_server_errors is False
    assert bench.Backend.retry_server_errors is False


def _kept(tmp_path):
    d = tmp_path / "discarded" / "Q-1" / "with-mcp"
    return sorted(p.name for p in d.iterdir()) if d.exists() else []


def test_each_outage_attempt_is_kept_with_its_facts(rig, tmp_path):
    rig["plan"] = [_stream(E502)] * 2 + [_stream()]
    rig["run"]()
    kept = _kept(tmp_path)
    assert len([k for k in kept if k.endswith(".http-502.jsonl")]) == 2
    assert len([k for k in kept if k.endswith(".http-502.stderr") or
                k.endswith(".http-502.DONE")]) == 2
    facts = [json.loads((tmp_path / "discarded" / "Q-1" / "with-mcp" / k).read_text())
             for k in kept if k.endswith(".json")]
    assert len(facts) == 2 and {f["reason"] for f in facts} == {"http-502"}
    assert all(f["sandbox"].startswith("rep-") and f["started_utc"] for f in facts)
    assert all(k.startswith("rep_001.") for k in kept)
    assert "FINAL ANSWER" in (tmp_path / "stage" / "rep.jsonl").read_text()   # the kept run


def test_a_toolless_start_is_kept_and_the_retry_is_the_result(rig, tmp_path):
    rig["plan"] = [_stream(), _stream(mcp_tools=["lis_gene"])]
    rc, _dur, attempts = rig["run"](with_mcp=True)
    assert (rc, attempts) == (0, 2)
    kept = _kept(tmp_path)
    assert [k for k in kept if k.endswith(".jsonl")] and \
        all(".no-mcp-tools." in k for k in kept)
    stream = next(k for k in kept if k.endswith(".jsonl"))
    assert "mcp__" not in (tmp_path / "discarded" / "Q-1" / "with-mcp" / stream).read_text()


def test_three_toolless_starts_are_all_kept_before_the_run_stops(rig, tmp_path):
    rig["plan"] = [_stream()] * 3
    with pytest.raises(SystemExit):
        rig["run"](with_mcp=True)
    assert len([k for k in _kept(tmp_path) if k.endswith(".json")]) == 3
    assert not (tmp_path / "stage").exists()


def test_a_kept_run_leaves_nothing_in_discarded(rig, tmp_path):
    rig["plan"] = [_stream()]
    rig["run"]()
    assert _kept(tmp_path) == []
