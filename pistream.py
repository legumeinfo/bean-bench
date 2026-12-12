"""Read `pi --mode json` event streams: one CSV row of metrics per replicate,
plus a human-readable markdown transcript.

Only the event types below are used; everything else in the stream is ignored.
  session              id and start time
  message_end          a finished message; assistant ones carry text, thinking,
                       tool calls, stop reason and token usage; user ones
                       include markup-bounce notices
  tool_execution_end   one executed (or rejected) tool call
  agent_settled        end of the run; `aborted` marks an interrupted run
"""
import json
import re

# Text that markup-bounce.js sends back to the model; counting it in the raw
# stream tells us how often a model wrote tool calls out as plain text.
BOUNCE_MARKER = "a tool call written as text cannot run in this session"
FINAL_ANSWER = re.compile(r"^\s*\**FINAL ANSWER:?\**:?\s*(.+?)\s*$", re.I | re.M)

METRIC_COLS = [
    "timestamp", "exit_code", "status", "session_id", "duration_s", "turns",
    "tool_calls", "mcp_tool_calls", "tool_errors", "bounces", "stop_reason",
    "first_input_tokens", "total_input_tokens", "output_tokens",
    "stream_errors", "final_answer", "response_model", "thinking_level", "error",
    "first_cached_tokens",
]


def parse_events(path):
    run = {"session_id": "", "started": "", "turns": [], "tools": [],
           "aborted": False, "bounces": 0, "bad_lines": 0,
           "response_ids": [], "response_models": set(), "thinking_levels": set()}
    try:
        f = open(path, encoding="utf-8", errors="replace")
    except FileNotFoundError:
        return run
    with f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                ev = json.loads(line)
            except json.JSONDecodeError:
                run["bad_lines"] += 1
                continue
            kind = ev.get("type")
            if kind == "session":
                run["session_id"] = ev.get("id", "")
                run["started"] = ev.get("timestamp", "")
            elif kind == "message_end":
                msg = ev.get("message", {})
                if msg.get("role") == "user" and BOUNCE_MARKER in json.dumps(msg.get("content")):
                    run["bounces"] += 1
                if msg.get("role") != "assistant":
                    continue
                if msg.get("responseId"):
                    run["response_ids"].append(msg["responseId"])
                if msg.get("responseModel"):
                    # a local server reports a file path: keep only the file name
                    rm_ = msg["responseModel"]
                    run["response_models"].add(rm_.rsplit("/", 1)[-1] if rm_.startswith("/") else rm_)
                if msg.get("thinkingLevel"):
                    run["thinking_levels"].add(msg["thinkingLevel"])
                turn = {"texts": [], "thinking": [], "calls": [],
                        "stop": msg.get("stopReason", ""),
                        "err": msg.get("errorMessage", ""),
                        "usage": msg.get("usage") or {}}
                for part in msg.get("content", []):
                    ptype = part.get("type")
                    if ptype == "text":
                        turn["texts"].append(part.get("text", ""))
                    elif ptype == "thinking":
                        turn["thinking"].append(part.get("thinking", "") or part.get("text", ""))
                    elif ptype == "toolCall":
                        turn["calls"].append((part.get("toolCall") or {}).get("name", "?"))
                run["turns"].append(turn)
            elif kind == "tool_execution_end":
                run["tools"].append((ev.get("toolName", "?"), bool(ev.get("isError"))))
            elif kind == "agent_settled":
                run["aborted"] = bool(ev.get("aborted"))
    return run


def response_text(run):
    return "\n\n---\n\n".join(t for turn in run["turns"] for t in turn["texts"] if t)


def has_session(path):
    """True once pi has started a session: the run really happened."""
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return any('"type":"session"' in line for line in f)
    except FileNotFoundError:
        return False


def mcp_tools_offered(path):
    """How many MCP tools (mcp__*) pi offered the model, read from the
    toolsAdded list of its first system message; None when the stream has no
    system message. 0 means pi ran without them: its MCP connection failed."""
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                if '"role":"system"' not in line:
                    continue
                try:
                    msg = json.loads(line).get("message") or {}
                except ValueError:
                    continue
                if msg.get("role") == "system":
                    return sum(1 for t in msg.get("toolsAdded") or []
                               if str(t.get("name", "")).startswith("mcp__"))
    except FileNotFoundError:
        pass
    return None


# pi's errorMessage for a refused HTTP request starts with the status code
# ("502: {...}").
_HTTP_STATUS = re.compile(r"^\s*(\d{3})\b")


def server_error(run):
    """The HTTP status (500-599) of the error the run ended on, or None. pi stops
    after it has retried a request a few times itself, so a run that ends this way
    measured the server, not the model."""
    if not run["turns"]:
        return None
    last = run["turns"][-1]
    m = _HTTP_STATUS.match(last["err"] or "") if last["stop"] == "error" else None
    return int(m.group(1)) if m and 500 <= int(m.group(1)) <= 599 else None


def _prompt_tokens(usage):
    # llama.cpp reports reused (cached) prompt tokens separately from new ones
    return usage.get("input", 0) + usage.get("cacheRead", 0)


def metrics(run, exit_code, duration_s, stderr_tail=""):
    usage = [t["usage"] for t in run["turns"]]
    errors = [t["err"] for t in run["turns"] if t["err"]]
    if stderr_tail:
        errors.append(stderr_tail)
    if run["bad_lines"]:
        errors.append(f"{run['bad_lines']} malformed event line(s)")
    text = response_text(run)
    answers = FINAL_ANSWER.findall(text)
    status = "ok" if (exit_code == 0 and text and not run["aborted"]) else "failed"
    return {
        "timestamp": run["started"],
        "exit_code": exit_code,
        "status": status,
        "session_id": run["session_id"],
        "duration_s": round(duration_s, 1),
        "turns": len(run["turns"]),
        "tool_calls": len(run["tools"]),
        "mcp_tool_calls": sum(1 for name, _ in run["tools"] if name.startswith("mcp__")),
        "tool_errors": sum(1 for _, is_err in run["tools"] if is_err),
        "bounces": run["bounces"],
        "stop_reason": next((t["stop"] for t in reversed(run["turns"])
                             if t["stop"] and t["stop"] != "error"), ""),
        "first_input_tokens": next((_prompt_tokens(u) for u in usage if _prompt_tokens(u)), 0),
        "total_input_tokens": sum(_prompt_tokens(u) for u in usage),
        "output_tokens": sum(u.get("output", 0) for u in usage),
        "stream_errors": len(errors),
        "final_answer": answers[-1] if answers else "",
        "response_model": ";".join(sorted(run["response_models"])),
        "thinking_level": ";".join(sorted(run["thinking_levels"])),
        "error": ("; ".join(errors) or ("" if status == "ok" else f"exit={exit_code}"))[:300],
        # prompt tokens the server took from its cache on the first request: 0 when the
        # replicate started from an empty cache (blank if the server does not say)
        "first_cached_tokens": next((u.get("cacheRead", 0) for u in usage if _prompt_tokens(u)), ""),
    }


def write_markdown(path, title, run, row):
    lines = [
        f"# {title}",
        "",
        f"- session: `{run['session_id']}`",
        f"- started (UTC): {run['started']}",
        f"- duration: {row['duration_s']}s (exit code {row['exit_code']}, aborted={run['aborted']})",
        f"- assistant turns: {row['turns']}, tool calls: {row['tool_calls']}"
        f" ({row['tool_errors']} errors), markup bounces: {row['bounces']}",
        f"- tokens: first input={row['first_input_tokens']} total input={row['total_input_tokens']}"
        f" output={row['output_tokens']}",
    ]
    if run["tools"]:
        lines += ["", "## Tool calls", ""]
        lines += [f"- `{name}`{' **ERROR**' if err else ''}" for name, err in run["tools"]]
    thinking = [t for turn in run["turns"] for t in turn["thinking"] if t]
    if thinking:
        lines += ["", "## Thinking", "", "\n\n".join(thinking)]
    lines += ["", "## Response", "", response_text(run) or "*(no text output)*"]
    if row["error"]:
        lines += ["", "## Errors", "", row["error"]]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def last_event_is_generation(path):
    """True while an assistant message is streaming (last event is a delta or
    the start of an assistant message). Used by the host watchdog."""
    try:
        with open(path, "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 8192))
            tail = f.read().decode("utf-8", "replace").strip().splitlines()
        ev = json.loads(tail[-1]) if tail else {}
    except (OSError, json.JSONDecodeError, IndexError):
        return False
    kind = ev.get("type", "")
    if kind == "message_update":
        return True
    return kind == "message_start" and ev.get("message", {}).get("role") == "assistant"
