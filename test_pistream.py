"""Tests for pistream helpers that bench.py relies on to classify a replicate."""
import json

import pistream


def _stream(tmp_path, tools):
    msg = {"role": "system", "content": "", "sections": {}}
    if tools is not None:
        msg["toolsAdded"] = [{"name": n, "description": ""} for n in tools]
    events = [{"type": "session", "version": 3, "id": "x"}, {"type": "agent_start"},
              {"type": "turn_start"}, {"type": "message_start", "message": msg}]
    p = tmp_path / "rep.jsonl"
    p.write_text("".join(json.dumps(e, separators=(",", ":")) + "\n" for e in events))
    return p


def test_counts_the_mcp_tools_offered(tmp_path):
    p = _stream(tmp_path, ["mcp__legumista__lis_find", "mcp__legumista__lis_gene", "read"])
    assert pistream.mcp_tools_offered(p) == 2


def test_a_run_whose_mcp_connection_failed_offers_none(tmp_path):
    # pi leaves toolsAdded out of the system message when no tools were added
    assert pistream.mcp_tools_offered(_stream(tmp_path, None)) == 0
    assert pistream.mcp_tools_offered(_stream(tmp_path, ["read"])) == 0


def test_no_system_message_or_no_file_is_unknown(tmp_path):
    p = tmp_path / "rep.jsonl"
    p.write_text('{"type":"session","version":3}\n')
    assert pistream.mcp_tools_offered(p) is None
    assert pistream.mcp_tools_offered(tmp_path / "missing.jsonl") is None


def _ended(tmp_path, stop, err):
    events = [{"type": "session", "version": 3, "id": "x"},
              {"type": "message_end", "message": {"role": "assistant", "content": [],
                                                   "stopReason": stop, "errorMessage": err}}]
    p = tmp_path / "rep.jsonl"
    p.write_text("".join(json.dumps(e) + "\n" for e in events))
    return pistream.parse_events(p)


def test_a_run_that_ended_on_a_provider_502_is_a_server_error(tmp_path):
    err = '502: {"message":"Provider returned error","code":502}'
    assert pistream.server_error(_ended(tmp_path, "error", err)) == 502


def test_client_errors_and_normal_ends_are_not_server_errors(tmp_path):
    assert pistream.server_error(_ended(tmp_path, "error", "400: bad request")) is None
    assert pistream.server_error(_ended(tmp_path, "error", "429: rate limited")) is None
    assert pistream.server_error(_ended(tmp_path, "error", "terminated")) is None
    assert pistream.server_error(_ended(tmp_path, "stop", "")) is None
    assert pistream.server_error(pistream.parse_events(tmp_path / "missing.jsonl")) is None
