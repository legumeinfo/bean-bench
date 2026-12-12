#!/usr/bin/env python3
"""Replicated LLM-agent runs, each in a fresh network-allowlisted microVM.

One *experiment* (experiments/*.toml: questions, conditions, replicates, limits)
is run against one *model* (models/*.toml: a llama.cpp server, any other
OpenAI-compatible server, or an OpenRouter model, and how pi talks to it). Every replicate boots a new microsandbox (msb)
VM that runs pi once and exits; the host only watches files the VM writes to a
mounted directory.

  bench.py check  EXPERIMENT --model MODEL    preflight: config, msb, KVM, model backend
  bench.py run    EXPERIMENT --model MODEL    run it (add --dry-run to print the plan)
  bench.py clear  RESULTS_DIR Q/COND...       set whole question x condition cells aside to rerun
  bench.py report RESULTS_DIR                 per question x condition summary
  bench.py upstream RESULTS_DIR               verify provider and cost of every request (OpenRouter)
  bench.py stage  [--volume NAME]             install pinned pi into the msb volume

See README.md for the isolation model and output layout.
"""
import argparse
import csv
import ipaddress
import json
import os
import random
import re
import shlex
import shutil
import signal
import socket
import statistics
import subprocess
import sys
import tempfile
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pistream  # noqa: E402  (lives next to this file)

GUEST_DIR = HERE / "guest"
PI_DIR = HERE / "pi"


def log(msg):
    print(f"\033[1;34m[bench]\033[0m {msg}", flush=True)


def warn(msg):
    print(f"\033[1;33m[warn]\033[0m {msg}", file=sys.stderr, flush=True)


def die(msg):
    print(f"\033[1;31m[error]\033[0m {msg}", file=sys.stderr)
    sys.exit(1)


def now_utc():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


# --------------------------------------------------------------------------- config

@dataclass
class Model:
    label: str                   # human name, recorded in every result row
    backend: str = "llama.cpp"   # "llama.cpp", "openai" (any OpenAI-compatible server) or "openrouter"
    model_id: str = "default"    # the name the server serves; llama.cpp ignores it; OpenRouter: model slug
    server: str = ""             # base URL of a llama.cpp or OpenAI-compatible server
    api_key_env: str = ""        # name of the host env var holding the key, if the backend needs one
    thinking: str = ""           # pi --thinking level; empty = pi's default
    context_window: int = 131072
    max_tokens: int = 32000
    reasoning: bool = True
    sampling: dict = field(default_factory=dict)   # e.g. {temperature = 0.3}
    routing: dict = field(default_factory=dict)    # OpenRouter provider routing
    compat: dict = field(default_factory=dict)     # pi openai-completions compat overrides
    source: str = ""

    @property
    def slug(self):
        return re.sub(r"[^A-Za-z0-9._-]+", "-", self.label).strip("-")


@dataclass
class Experiment:
    name: str
    system_prompt: str
    questions: list            # [(question_id, prompt_text)]
    conditions: dict           # name -> uses MCP (bool)
    replicates: int = 50
    order: str = "interleaved"
    seed: int = 1
    mcp_servers: dict = field(default_factory=dict)
    mcp_tools: list = field(default_factory=list)
    tool_budget: int = 40
    bounce_max: int = 2
    timeout_s: int = 900
    stall_timeout_s: int = 240
    stream_stall_s: int = 300
    retries: int = 3
    pause_s: float = 2
    image: str = "node:24-alpine"
    memory: str = "1G"
    cpus: int = 1
    pi_volume: str = "pi-payload"
    source: str = ""


def load_model(path, server_override=None):
    path = Path(path)
    d = tomllib.loads(path.read_text())
    backend = d.get("backend", "llama.cpp")
    if backend not in BACKENDS:
        die(f"{path}: backend must be one of {', '.join(BACKENDS)}")
    m = Model(label=d["label"], backend=backend,
              model_id=d.get("model_id", d.get("pi_model_id", "default")),
              api_key_env=d.get("api_key_env", "OPENROUTER_API_KEY" if backend == "openrouter" else ""),
              thinking=d.get("thinking", ""),
              context_window=d.get("context_window", 131072),
              max_tokens=d.get("max_tokens", 32000),
              reasoning=d.get("reasoning", True),
              sampling=d.get("sampling", {}), routing=d.get("routing", {}),
              compat=d.get("compat", {}), source=str(path))
    unknown = set(m.compat) - PI_COMPAT_KEYS
    if unknown:
        die(f"{path}: unknown [compat] key(s) {', '.join(sorted(unknown))}; pi would ignore them")
    if backend in ("llama.cpp", "openai"):
        m.server = (server_override or os.environ.get("BENCH_SERVER_URL") or d.get("server", "")).rstrip("/")
        if not m.server:
            die(f"{path}: no server URL (set 'server', BENCH_SERVER_URL or --server)")
    elif backend == "openrouter" and not m.routing.get("order"):
        warn(f"{path}: no [routing] order: OpenRouter may send each request to a "
             "different upstream provider and quantization")
    return m


def load_questions(spec, base):
    """A question source is a .txt file (one question, id = file stem) or a
    .jsonl file with one {"id": ..., "prompt": ...} object per line."""
    files = spec if isinstance(spec, list) else [spec]
    questions = []
    for name in files:
        p = (base / name).resolve()
        if p.suffix == ".jsonl":
            for n, line in enumerate(p.read_text().splitlines(), 1):
                if line.strip():
                    q = json.loads(line)
                    if not {"id", "prompt"} <= q.keys():
                        die(f"{p}:{n}: each line needs 'id' and 'prompt'")
                    questions.append((q["id"], q["prompt"]))
        else:
            questions.append((p.stem, p.read_text().strip()))
    ids = [q for q, _ in questions]
    dupes = {q for q in ids if ids.count(q) > 1}
    if dupes:
        die(f"duplicate question ids: {', '.join(sorted(dupes))}")
    for qid in ids:
        if not re.fullmatch(r"[A-Za-z0-9._-]+", qid):
            die(f"question id {qid!r} must be usable as a directory name")
    return questions


def load_experiment(path):
    path = Path(path)
    base = path.parent
    d = tomllib.loads(path.read_text())
    lim, sb, mcp = d.get("limits", {}), d.get("sandbox", {}), d.get("mcp", {})
    conds = {name: bool(c.get("mcp", False)) for name, c in d["conditions"].items()}
    if d.get("order", "interleaved") not in ("interleaved", "blocked"):
        die(f"{path}: order must be 'interleaved' or 'blocked'")
    if any(conds.values()) and not mcp.get("servers"):
        die(f"{path}: a condition uses MCP but [mcp.servers] is empty")
    return Experiment(
        name=d.get("name", path.stem),
        system_prompt=(base / d["system_prompt"]).read_text().strip(),
        questions=load_questions(d["questions"], base),
        conditions=conds,
        replicates=d.get("replicates", 50),
        order=d.get("order", "interleaved"),
        seed=d.get("seed", 1),
        mcp_servers=mcp.get("servers", {}),
        mcp_tools=mcp.get("allow_tools", []),
        tool_budget=lim.get("tool_budget", 40),
        bounce_max=lim.get("markup_bounce_max", 2),
        timeout_s=lim.get("timeout_s", 900),
        stall_timeout_s=lim.get("stall_timeout_s", 240),
        stream_stall_s=lim.get("stream_stall_s", 300),
        retries=lim.get("retries", 3),
        pause_s=lim.get("pause_s", 2),
        image=sb.get("image", "node:24-alpine"),
        memory=sb.get("memory", "1G"),
        cpus=sb.get("cpus", 1),
        pi_volume=sb.get("pi_volume", "pi-payload"),
        source=str(path),
    )


# --------------------------------------------------------------------------- model backends

def resolve_ipv4(host):
    try:
        return sorted({a[4][0] for a in socket.getaddrinfo(host, None, socket.AF_INET)})
    except (socket.gaierror, TypeError):
        return []


def http_json(url, headers=None, timeout=10, method="GET", body=None):
    data = None
    if body is not None:
        data, method = json.dumps(body).encode(), "POST"
        headers = {**(headers or {}), "Content-Type": "application/json"}
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read() or b"null")


# Error text (pi's errorMessage, or its stderr) that means the provider refused the
# request for quota, rate or credit reasons. Such a replicate measured the account,
# not the model: it is discarded and the run stops, to be resumed later.
QUOTA_RE = re.compile(r"\b429\b|\b402\b|rate[- ]?limit|quota|free-models-per|"
                      r"insufficient (?:credits|balance)|requires more credits|"
                      r"limit exceeded|(?:key|credit|spend(?:ing)?) limit", re.IGNORECASE)


def allow_rules(host, port, pin_ips=True):
    """msb rules for one TCP endpoint: its name, plus its current IPv4
    addresses. msb's domain rules depend on DNS entries that can expire
    mid-run; IP rules classify deterministically. Resolved afresh for every
    VM, so rotating CDN addresses are picked up. IPv6 is skipped: node falls
    back to IPv4 when v6 is unrouted."""
    rules = ["--net-rule", f"allow@{host}:tcp:{port}"]
    if pin_ips:
        for ip in resolve_ipv4(host):
            if ip != host:
                rules += ["--net-rule", f"allow@{ip}:tcp:{port}"]
    return rules


class Backend:
    """Where the model runs, seen from the host. Subclasses fill in the parts
    that differ; the replicate loop only talks to this interface."""
    provider = "bench"           # pi provider name in models.json / --model
    # Whether a run that ends on an HTTP 5xx is the server's fault, to be discarded and
    # retried (run_replicate). Not on a local server: llama-server also answers 500 for
    # things the model did (a tool call it cannot parse), and those are data.
    retry_server_errors = False

    def __init__(self, model):
        self.model = model

    def pi_model(self):
        return f"{self.provider}/{self.model.model_id}"

    def pi_provider(self):
        raise NotImplementedError

    def net_rules(self):
        raise NotImplementedError

    def problems(self):
        return []

    def identity(self):
        return {}

    def busy(self):
        """True/False if we can tell whether the model is generating, else None."""
        return None

    def before_replicate(self):
        """Runs before every attempt of every replicate, before its VM boots."""
        pass

    def after_replicate(self, metrics, tag):
        """Runs once a replicate's row is written; may stop the run."""
        pass

    def secret(self):
        """A credential to hand to the VM (as a file, never on a command line)."""
        return None

    def describe_replicate(self, run):
        """Extra per-replicate facts for results.csv."""
        return {}

    def models_json(self):
        entry = {
            "id": self.model.model_id, "name": self.model.label, "type": "chat",
            "reasoning": self.model.reasoning, "input": ["text"],
            "contextWindow": self.model.context_window, "maxTokens": self.model.max_tokens,
            "cost": {"input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0},
        }
        if self.model.sampling:
            entry["samplingParams"] = self.model.sampling
        if self.model.compat:
            entry["compat"] = dict(self.model.compat)
        provider = self.pi_provider()
        provider["models"] = [self.model_entry_extras(entry)]
        return {"$schema": "https://pi.dev/schemas/models.schema.json",
                "providers": {self.provider: provider}}

    def model_entry_extras(self, entry):
        return entry


# Options of pi's openai-completions provider that a model file's [compat] table may set
# (pi's getCompat, in the pinned release). A misspelt key would be ignored silently.
PI_COMPAT_KEYS = {
    "supportsStore", "supportsDeveloperRole", "supportsReasoningEffort",
    "supportsUsageInStreaming", "supportsFinishReason", "maxTokensField",
    "requiresToolResultName", "requiresAssistantAfterToolResult", "requiresThinkingAsText",
    "requiresReasoningContentOnAssistantMessages", "thinkingFormat", "chatTemplateKwargs",
    "chatTemplateArgs", "supportsThinkingTokenBudget", "thinkingTokenBudgetField",
    "supportsStrictMode", "supportsMidConvoSystemMessages", "supportsMidConvoToolAdditions",
    "sendSessionAffinityHeaders", "sessionAffinityFormat", "vllmPriority",
}

# msb resolves this name, inside a VM, to the host it runs on; `allow@host` rules open
# single ports of it (checked with msb 0.7.11: other host ports and the internet stay closed).
GUEST_HOST_ALIAS = "host.microsandbox.internal"


def is_loopback(host):
    try:
        return host == "localhost" or ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def _file_names(d):
    """A server's self-description with absolute paths cut to their last part, so no
    host layout ends up in run.json."""
    return {k: (Path(v).name if isinstance(v, str) and v.startswith("/") else v)
            for k, v in d.items()}


class OpenAICompatible(Backend):
    """Any server with the OpenAI chat-completions API on your own hardware: vLLM,
    SGLang, llama.cpp, Ollama, LM Studio, llama-swap and the like. `server` is its base
    URL as the server documents it, with or without /v1. A server on this machine
    (localhost) is reached from the VMs through msb's host alias; any other is reached
    at its pinned IPv4 address."""
    provider = "local"
    # pi's defaults for an unknown base URL are OpenAI's own API: the system prompt as
    # role "developer", which many chat templates reject or drop, "store", and
    # max_completion_tokens, which some servers ignore. These suit local servers; a
    # model file's [compat] table overrides them.
    compat_defaults = {"supportsDeveloperRole": False, "supportsStore": False,
                       "maxTokensField": "max_tokens"}

    def __init__(self, model):
        super().__init__(model)
        u = urlparse(model.server)
        self.scheme, self.host = u.scheme or "http", u.hostname
        self.port = u.port or (443 if self.scheme == "https" else 80)
        self.path = u.path.rstrip("/") or "/v1"
        self.root = f"{self.scheme}://{self.host}:{self.port}"
        self.url = self.root + self.path              # as seen from this host
        self.loopback = is_loopback(self.host)
        ips = [] if self.loopback else resolve_ipv4(self.host)
        self.ip = ips[0] if ips else None
        self._kind = None

    # -- talking to the server from the host
    def key(self):
        return os.environ.get(self.model.api_key_env, "") if self.model.api_key_env else ""

    def auth(self):
        return {"Authorization": f"Bearer {self.key()}"} if self.key() else {}

    def get(self, path, timeout=10):
        return http_json(self.root + path, headers=self.auth(), timeout=timeout)

    def served(self):
        """The server's entry for model_id in /v1/models, or None; and every id it lists."""
        data = http_json(self.url + "/models", headers=self.auth()).get("data") or []
        ids = [m.get("id") for m in data]
        return next((m for m in data if m.get("id") == self.model.model_id), None), ids

    def kind(self):
        """Which server this is, from the endpoints only it has (best effort)."""
        if self._kind is None:
            self._kind = "unknown"
            for kind, path in (("ollama", "/api/version"), ("llama.cpp", "/props"),
                               ("vllm", "/version"), ("lmstudio", "/api/v0/models")):
                try:
                    reply = self.get(path, timeout=3)
                except (OSError, ValueError):
                    continue
                if kind == "vllm" and not (isinstance(reply, dict) and "version" in reply):
                    continue
                self._kind = kind
                break
        return self._kind

    # -- what the VM gets
    def pi_provider(self):
        if self.loopback:
            host = GUEST_HOST_ALIAS
        else:   # plain http on a LAN: the pinned IP (https needs the name)
            host = self.ip if (self.ip and self.scheme == "http") else self.host
        return {"baseUrl": f"{self.scheme}://{host}:{self.port}{self.path}",
                "api": "openai-completions",
                "apiKey": "$BENCH_API_KEY" if self.key() else "sk-local-noop"}

    def model_entry_extras(self, entry):
        entry["compat"] = {**self.compat_defaults, **entry.get("compat", {})}
        return entry

    def net_rules(self):
        if self.loopback:
            return ["--net-rule", f"allow@host:tcp:{self.port}"]
        return allow_rules(self.host, self.port)

    def secret(self):
        return self.key() or None

    # -- checks
    def problems(self):
        if self.model.api_key_env and not self.key():
            return [f"environment variable {self.model.api_key_env} is not set"]
        if self.loopback and self.scheme == "https":
            return [f"{self.model.server}: a server on this machine must be plain http "
                    f"(the VMs reach it as {GUEST_HOST_ALIAS}, which its certificate cannot name)"]
        try:
            entry, ids = self.served()
        except urllib.error.HTTPError as e:
            return [f"{self.url}/models refused (HTTP {e.code})"
                    + (": set api_key_env if the server needs a key" if e.code in (401, 403) else "")]
        except (OSError, ValueError) as e:
            return [f"no OpenAI-compatible server at {self.url} ({e})"]
        if entry is None and ids:
            return [f"the server does not list model_id {self.model.model_id!r}; it serves: "
                    + ", ".join(map(str, ids[:20]))]
        self.check_context()
        if self.kind() == "ollama":
            ignored = sorted(set(self.model.sampling) - {"temperature", "top_p", "seed",
                                                         "presence_penalty", "frequency_penalty"})
            if ignored:
                warn(f"Ollama's OpenAI endpoint ignores {', '.join(ignored)}: set them in a "
                     f"Modelfile (PARAMETER ...) or the run does not use them")
        return self.probe()

    def context_length(self):
        """The context the server will actually give model_id, where it says."""
        kind = self.kind()
        try:
            if kind == "llama.cpp":
                return (self.get("/props").get("default_generation_settings") or {}).get("n_ctx")
            if kind == "ollama":
                running = self.get("/api/ps").get("models") or []
                return next((m.get("context_length") for m in running
                             if m.get("name") == self.model.model_id), None)
            entry, _ = self.served()
            return (entry or {}).get("max_model_len") or (entry or {}).get("max_context_length")
        except (OSError, ValueError, AttributeError):
            return None

    def check_context(self):
        n = self.context_length()
        if n and n < self.model.context_window:
            warn(f"the server gives {self.model.model_id} a {n}-token context, less than "
                 f"context_window = {self.model.context_window} in {self.model.source}. Long "
                 f"MCP runs may be cut off; raise the server's limit or lower context_window.")
        elif n is None and self.kind() == "ollama":
            warn("Ollama has not loaded the model yet, so its context length is unknown. "
                 "Ollama's default is only a few thousand tokens: set OLLAMA_CONTEXT_LENGTH "
                 "(or num_ctx in a Modelfile) to at least context_window.")

    def probe(self):
        """One tiny request with a tool attached, the way pi will send it: catches a
        server started without tool calling (vLLM needs --enable-auto-tool-choice and a
        --tool-call-parser) or a model that has none, before any VM boots."""
        compat = self.model_entry_extras({"compat": dict(self.model.compat)})["compat"]
        body = {**self.model.sampling, "model": self.model.model_id, "stream": False,
                compat.get("maxTokensField", "max_completion_tokens"): 16,
                "messages": [{"role": "system", "content": "You are a test."},
                             {"role": "user", "content": "Reply with the word OK."}],
                "tools": [{"type": "function", "function": {
                    "name": "noop", "description": "Does nothing.",
                    "parameters": {"type": "object", "properties": {}}}}]}
        try:
            reply = http_json(f"{self.url}/chat/completions", headers=self.auth(), body=body,
                              timeout=300)
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:300]
            hint = ""
            if "tool" in detail.lower():
                hint = (" -- the server or model has no tool calling, which the MCP "
                        "conditions need (vLLM: --enable-auto-tool-choice --tool-call-parser "
                        "<parser>; llama.cpp: --jinja)")
            return [f"test request refused (HTTP {e.code}): {detail}{hint}"]
        except OSError as e:
            return [f"test request failed: {e}"]
        log(f"test request served by {self.kind()} server as {reply.get('model', '?')}")
        return []

    def identity(self):
        """What the server says it serves (no address, no paths)."""
        info = {"backend": self.model.backend, "server": self.kind(),
                "model_id": self.model.model_id}
        try:
            entry, _ = self.served()
            if entry:
                info["served"] = _file_names(entry)
        except (OSError, ValueError, AttributeError):
            pass
        info["context_length"] = self.context_length()
        try:
            if self.kind() == "vllm":
                info["version"] = self.get("/version").get("version")
            elif self.kind() == "ollama":
                info["version"] = self.get("/api/version").get("version")
                show = http_json(f"{self.root}/api/show", headers=self.auth(), timeout=10,
                                 body={"model": self.model.model_id})
                info["details"] = show.get("details")
            elif self.kind() == "llama.cpp":
                props = self.get("/props")
                info["model_file"] = Path(props.get("model_path", "")).name
                info["build"] = props.get("build_info", "")
            elif self.kind() == "lmstudio":
                m = self.get(f"/api/v0/models/{urllib.parse.quote(self.model.model_id, safe='')}")
                info["details"] = {k: m.get(k) for k in ("quantization", "arch", "max_context_length")}
        except (OSError, ValueError, AttributeError):
            pass
        return info

    def busy(self):
        """vLLM and SGLang report running requests in /metrics; llama.cpp in /slots."""
        try:
            if self.kind() == "llama.cpp":
                return any(s.get("is_processing") for s in self.get("/slots", timeout=3))
            if self.kind() == "vllm":
                req = urllib.request.Request(self.root + "/metrics", headers=self.auth())
                with urllib.request.urlopen(req, timeout=3) as r:
                    text = r.read().decode("utf-8", "replace")
                running = re.findall(r"^(?:vllm:num_requests_running|sglang:num_running_reqs)"
                                     r"(?:\{[^}]*\})?\s+([\d.eE+-]+)$", text, re.M)
                return any(float(v) > 0 for v in running) if running else None
        except (OSError, ValueError, TypeError, AttributeError):
            return None
        return None


class LlamaCpp(OpenAICompatible):
    """A llama.cpp server. pi gets no [compat] defaults here: the model file's
    [compat] table sets them.

    Every replicate starts from an empty server cache. Before each attempt every KV
    slot is erased (POST /slots/N?action=erase, which needs llama-server
    --slot-save-path). An erase alone is not enough: llama-server's RAM prompt cache
    (--cache-ram, on by default) keeps prompts that left a slot and hands them to a
    later request, even after every slot is erased, so `check` tests for that and
    refuses a server where it happens (start it with --cache-ram 0). Each replicate's
    first request is then checked as well: the server must report that it reused no
    cached prompt tokens, or the run stops."""
    provider = "llama"
    compat_defaults = {}
    reset_tested = False

    def kind(self):
        return "llama.cpp"

    def model_entry_extras(self, entry):
        return entry        # [compat], if any, is already in the entry

    def problems(self):
        try:
            self.get("/health")
        except (OSError, ValueError):
            return [f"llama.cpp server not healthy at {self.root}/health"]
        self.check_context()
        return self.probe() or self.reset_problems()

    def identity(self):
        info = super().identity()
        info["backend"] = "llama.cpp"
        try:
            info["model_ids"] = [Path(m.get("id") or "").name
                                 for m in self.get("/v1/models").get("data", [])]
            props = self.get("/props")
            info["slots"] = props.get("total_slots")
            info["n_ctx"] = (props.get("default_generation_settings") or {}).get("n_ctx")
        except (OSError, ValueError, AttributeError):
            pass
        info["kv_reset"] = ("every slot erased before each attempt; prompt cache "
                            + ("tested: nothing survives an erase" if self.reset_tested
                               else "not tested"))
        return info

    # -- the reset
    def wait_idle(self, limit_s=900):
        """Wait until no slot is generating (another client may be using the server)."""
        t0, said = time.monotonic(), False
        while any(s.get("is_processing") for s in self.get("/slots", timeout=15)):
            if not said:
                log("llama-server is busy with another request; waiting for it to finish")
                said = True
            if time.monotonic() - t0 > limit_s:
                raise RuntimeError(f"llama-server stayed busy for {limit_s}s")
            time.sleep(5)

    def reset(self):
        """Erase every slot's KV cache. Returns the number of tokens erased."""
        self.wait_idle()
        erased = 0
        for slot in self.get("/slots", timeout=15):
            try:
                reply = http_json(f"{self.root}/slots/{slot['id']}?action=erase", body={},
                                  timeout=120)
            except urllib.error.HTTPError as e:
                detail = e.read().decode("utf-8", "replace")[:200]
                hint = (" -- start llama-server with --slot-save-path <dir>"
                        if "slot-save-path" in detail or e.code == 501 else "")
                raise RuntimeError(f"slot {slot['id']} erase refused (HTTP {e.code}): "
                                   f"{detail}{hint}") from None
            if not isinstance(reply, dict) or "n_erased" not in reply:
                raise RuntimeError(f"slot {slot['id']} erase gave an unexpected reply: {reply!r:.200}")
            erased += reply["n_erased"]
        return erased

    def cached_tokens(self, tag, n):
        """Send one ~1,500-token prompt unique to `tag` and `n`; return the prompt
        tokens the server says it took from its cache."""
        filler = " ".join(f"Line {i} of test prompt {n}." for i in range(150))
        body = {"model": self.model.model_id, "max_tokens": 1, "temperature": 0,
                "messages": [{"role": "system", "content": f"{tag}-{n}. {filler}"},
                             {"role": "user", "content": "Reply OK."}],
                "chat_template_kwargs": {"enable_thinking": False}}
        reply = http_json(f"{self.url}/chat/completions", body=body, timeout=600)
        timings = reply.get("timings") or {}
        if "cache_n" in timings:
            return timings["cache_n"]
        return ((reply.get("usage") or {}).get("prompt_tokens_details") or {}).get("cached_tokens", 0)

    def reset_problems(self):
        """Fill more prompts than there are slots, so the first leaves its slot (to the
        RAM prompt cache, if there is one); erase every slot; send the first again. A
        server that reuses any of it cannot give replicates an empty start."""
        tag = f"bench-reset-test-{random.randrange(16**8):08x}"
        try:
            self.reset()
            n_slots = len(self.get("/slots", timeout=15))
            for n in range(n_slots + 1):
                self.cached_tokens(tag, n)
            self.reset()
            reused = self.cached_tokens(tag, 0)
            self.reset()
        except RuntimeError as e:
            return [f"cannot reset the llama.cpp server: {e}"]
        except (OSError, ValueError, TypeError, KeyError) as e:
            return [f"llama.cpp reset test failed: {e}"]
        if reused:
            return [f"llama-server reused {reused} cached prompt tokens after every slot was "
                    f"erased: its RAM prompt cache survives an erase, so a replicate could "
                    f"start from an earlier one's prompt. Restart llama-server with "
                    f"--cache-ram 0 (keep --slot-save-path)."]
        log("reset test passed: after erasing every slot the server reused no cached tokens")
        LlamaCpp.reset_tested = True
        return []

    def before_replicate(self):
        try:
            self.reset()
        except (RuntimeError, OSError, ValueError, TypeError, KeyError) as e:
            die(f"could not reset llama-server before a replicate ({e}); stopping so no "
                f"replicate starts from a used cache. Fix the server, then rerun with --resume.")

    def after_replicate(self, metrics, tag):
        reused = metrics.get("first_cached_tokens")
        if reused:
            die(f"{tag}: the server reused {reused} cached prompt tokens on this replicate's "
                f"first request, so it did not start from an empty cache (row kept in "
                f"results.csv). Check llama-server's flags (--cache-ram 0), then --resume.")


class OpenRouter(Backend):
    """A hosted model through OpenRouter. The API key is read from the host
    environment variable named by api_key_env and reaches the VM as a file
    that the guest deletes after loading; it never appears on a command line,
    in a config file or in results."""
    provider = "openrouter-bench"
    retry_server_errors = True   # a 5xx here is the upstream provider failing
    host, port = "openrouter.ai", 443
    api = "https://openrouter.ai/api/v1"

    def key(self):
        return os.environ.get(self.model.api_key_env, "")

    def auth(self):
        return {"Authorization": f"Bearer {self.key()}"}

    def pi_provider(self):
        return {"baseUrl": self.api, "api": "openai-completions",
                "apiKey": "$BENCH_API_KEY"}        # set inside the VM from the key file

    def model_entry_extras(self, entry):
        routing = {"data_collection": "deny", "require_parameters": True, **self.model.routing}
        entry["compat"] = {**entry.get("compat", {}), "openRouterRouting": routing}
        return entry

    def net_rules(self):
        # Domain rule only: OpenRouter sits behind Cloudflare, and allowing a
        # Cloudflare edge IP would open every site that edge serves (including
        # the MCP server, which the no-MCP arm must not reach).
        return allow_rules(self.host, self.port, pin_ips=False)

    def secret(self):
        return self.key()

    def endpoints(self):
        slug = urllib.parse.quote(self.model.model_id, safe="/:")
        return http_json(f"{self.api}/models/{slug}/endpoints").get("data", {}).get("endpoints", [])

    def problems(self):
        problems = []
        if not self.key():
            return [f"environment variable {self.model.api_key_env} is not set"]
        try:
            info = http_json(f"{self.api}/key", headers=self.auth()).get("data") or {}
            free = info.get("free_model_daily_requests") or {}
            if self.model.model_id.endswith(":free") and free:
                log(f"free-model requests today (UTC): {free.get('used')} used, "
                    f"{free.get('remaining')} of {free.get('limit')} left. Every turn of every "
                    f"replicate is one request; MCP replicates often take 5-20.")
                if (free.get("limit") or 0) < 1000:
                    warn("this account has the low free-model ceiling (under 10 credits ever "
                         "purchased): far too few requests for a full experiment")
        except urllib.error.HTTPError as e:
            problems.append(f"OpenRouter rejected the API key (HTTP {e.code})")
            return problems
        except OSError as e:
            problems.append(f"OpenRouter unreachable: {e}")
            return problems
        try:
            eps = self.endpoints()
        except (OSError, ValueError) as e:
            return problems + [f"cannot list endpoints for {self.model.model_id}: {e}"]
        if not eps:
            problems.append(f"OpenRouter has no endpoints for {self.model.model_id}")
        wanted = [p.lower() for p in self.model.routing.get("order", [])]
        usable = [e for e in eps if "tools" in (e.get("supported_parameters") or [])]
        names = {e.get("provider_name", "").lower() for e in usable} | \
                {e.get("tag", "").lower() for e in usable} | \
                {e.get("tag", "").split("/")[0].lower() for e in usable}
        for p in wanted:
            if p not in names:
                problems.append(f"routing provider {p!r} not found among tool-capable endpoints "
                                f"for {self.model.model_id} (see `bench.py check` output)")
        if not problems:
            problems += self.probe()
        return problems

    def probe(self):
        """One tiny request with the real routing preferences: the only way to learn
        before a run that no endpoint satisfies them (for example a data policy that
        excludes every provider of a free model)."""
        routing = self.model_entry_extras({})["compat"]["openRouterRouting"]
        body = {**self.model.sampling, "model": self.model.model_id, "max_tokens": 16,
                "provider": routing,
                "messages": [{"role": "user", "content": "Reply with the word OK."}]}
        try:
            reply = http_json(f"{self.api}/chat/completions", headers=self.auth(), body=body,
                              timeout=120)
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:300]
            hint = ""
            if "data policy" in detail.lower() or "no endpoints found" in detail.lower():
                hint = (" -- no endpoint meets the routing preferences. If it is the data policy: "
                        "this model's providers may store or train on prompts, which "
                        "data_collection = \"deny\" excludes. Allow it in [routing] only if that "
                        "is acceptable for these prompts, and check the privacy settings of your "
                        "OpenRouter account.")
            elif QUOTA_RE.search(detail):
                hint = (" -- a quota, rate or spending limit: wait for it to reset, or raise the "
                        "API key's credit limit in your OpenRouter key settings")
            return [f"test request refused (HTTP {e.code}): {detail}{hint}"]
        except OSError as e:
            return [f"test request failed: {e}"]
        log(f"test request served by {reply.get('provider', '?')} ({reply.get('model', '?')})")
        return []

    def identity(self):
        info = {"backend": "openrouter", "model_id": self.model.model_id,
                "routing": self.model_entry_extras({})["compat"]["openRouterRouting"]}
        try:
            info["endpoints"] = [
                {k: e.get(k) for k in ("provider_name", "tag", "quantization", "context_length")}
                for e in self.endpoints()]
        except (OSError, ValueError):
            pass
        return info

    def generation(self, gen_id):
        """(provider, cost in USD) of one request, from OpenRouter's generation stats."""
        g = http_json(f"{self.api}/generation?id={urllib.parse.quote(gen_id)}",
                      headers=self.auth()).get("data", {})
        return g.get("provider_name") or "?", float(g.get("total_cost") or 0)

    def describe_replicate(self, run):
        """Ask OpenRouter which upstream provider served each request and what
        it cost (generation stats appear a few seconds after a request, sometimes
        much later). A lookup that never answers is recorded as "N unknown": the
        provider and the cost of those requests are missing, not different."""
        providers, cost, missing = set(), 0.0, 0
        for gen_id in run.get("response_ids", []):
            for wait in (0, 2, 5, 10, 20):
                time.sleep(wait)
                try:
                    provider, c = self.generation(gen_id)
                    providers.add(provider)
                    cost += c
                    break
                except (OSError, ValueError):
                    continue
            else:
                missing += 1        # `bench.py upstream` fills these in later
        names = sorted(providers) + ([f"{missing} unknown"] if missing else [])
        return {"upstream": ";".join(names), "cost_usd": round(cost, 6)}


BACKENDS = {"llama.cpp": LlamaCpp, "openai": OpenAICompatible, "openrouter": OpenRouter}


def make_backend(model):
    return BACKENDS[model.backend](model)


# --------------------------------------------------------------------------- sandbox

def kvm_ready():
    return os.access("/dev/kvm", os.R_OK | os.W_OK)


def ensure_kvm_group():
    """msb needs /dev/kvm. If we lack access but belong to the kvm group in
    /etc/group (common right after usermod), re-exec under `sg kvm`."""
    if kvm_ready() or os.environ.get("BENCH_SG_KVM"):
        return
    if subprocess.run(["sg", "kvm", "-c", "true"], capture_output=True).returncode == 0:
        log("re-running under the kvm group (sg kvm)")
        os.environ["BENCH_SG_KVM"] = "1"
        os.execvp("sg", ["sg", "kvm", "-c", shlex.join([sys.executable, *sys.argv])])
    warn("/dev/kvm is not accessible and 'sg kvm' failed; msb cannot boot VMs")


def wait_kvm(limit_s=120):
    """msb VM lifecycle events trigger a udev reprocess of /dev/kvm during
    which it briefly loses group access; wait that out before each create."""
    t0 = time.monotonic()
    if not kvm_ready():
        warn("/dev/kvm not accessible; waiting for it to recover")
    while not kvm_ready():
        if time.monotonic() - t0 > limit_s:
            return False
        time.sleep(5)
    return True


def msb_rm(name):
    r = subprocess.run(["msb", "rm", "-f", name, "-q"], capture_output=True)
    if r.returncode != 0:
        warn(f"could not remove sandbox {name} (run: msb rm -f {name})")


def network_rules(backend, exp, with_mcp):
    """Deny everything except DNS and the model backend; MCP endpoints are
    added ONLY for MCP conditions, so the no-MCP arm cannot reach them even
    with a hand-rolled client."""
    rules = ["--no-net", "--net-rule", "allow@dns",
             "--no-dns-rebind-protection", "--net-strict=false", *backend.net_rules()]
    if with_mcp:
        for srv in exp.mcp_servers.values():
            u = urlparse(srv["url"])
            port = u.port or (443 if u.scheme == "https" else 80)
            if is_loopback(u.hostname):     # a server on this machine: that port only
                rules += ["--net-rule", f"allow@host:tcp:{port}"]
            else:
                rules += allow_rules(u.hostname, port)
    return rules


def guest_mcp_servers(exp):
    """[mcp.servers] as the VM sees them: a server on this machine is reached through
    msb's host alias."""
    out = {}
    for name, srv in exp.mcp_servers.items():
        u = urlparse(srv["url"])
        if is_loopback(u.hostname):
            netloc = f"{GUEST_HOST_ALIAS}:{u.port}" if u.port else GUEST_HOST_ALIAS
            srv = {**srv, "url": u._replace(netloc=netloc).geturl()}
        out[name] = srv
    return out


def build_guest_dirs(tmp, backend, exp):
    """One directory per condition, copied into each VM at /bench. The two
    differ only in mcp.json, which exists only for MCP conditions."""
    dirs = {}
    for cond, with_mcp in exp.conditions.items():
        d = Path(tmp) / cond
        shutil.copytree(GUEST_DIR, d)
        (d / "run-replicate.sh").chmod(0o755)
        (d / "models.json").write_text(json.dumps(backend.models_json(), indent=2))
        if with_mcp:
            (d / "mcp.json").write_text(json.dumps({"mcpServers": guest_mcp_servers(exp)},
                                                   indent=2))
        dirs[cond] = d
    return dirs


def msb_create_cmd(name, exp, backend, guest_dir, with_mcp, prompt, stage):
    tools = ",".join(exp.mcp_tools) if with_mcp else "none"
    return [
        "msb", "create", "--name", name, "--replace", "-q",
        "--init", "/bench/run-replicate.sh",
        "-H", "sandbox",                       # identical in every condition
        *network_rules(backend, exp, with_mcp),
        "--copy-dir", f"{guest_dir}:/bench",
        "--mount-named", f"{exp.pi_volume}:/payload",
        "--mount-dir", f"{stage}:/out",
        "--tmpfs", "/scratch:512M", "-w", "/scratch",
        "-m", exp.memory, "-c", str(exp.cpus),
        "--max-duration", f"{exp.timeout_s + 300}s",
        "-e", "HOME=/scratch",
        "-e", f"PI_MODEL={backend.pi_model()}",
        "-e", f"PI_THINKING={backend.model.thinking}",
        "-e", f"PI_PROMPT={prompt}",
        "-e", f"PI_SYSTEM_PROMPT={exp.system_prompt}",
        "-e", f"PI_TOOLS={tools}",
        "-e", f"PI_TOOL_BUDGET={exp.tool_budget}",
        "-e", f"PI_BOUNCE_MAX={exp.bounce_max}",
        exp.image,
    ]


# --------------------------------------------------------------------------- one replicate

DONE, BACKSTOP, DEAD = "done", "backstop", "dead"


def watch(stage, backend, exp):
    """Poll the VM's output dir until DONE appears.

    Returns DONE, BACKSTOP (timeout_s passed) or DEAD (infrastructure failure).
    DEAD means nothing was written within stall_timeout_s, or an assistant
    message is mid-stream but generation has stopped: on llama.cpp, the server
    has been idle for three checks; elsewhere, the stream has not grown for
    stream_stall_s. Idle periods during tool calls and between turns are
    normal and never count; long tool calls are bounded by timeout_s alone."""
    t0, idle = time.monotonic(), 0
    last_size, last_growth = 0, t0
    events = stage / "rep.jsonl"
    while not (stage / "DONE").exists():
        now = time.monotonic()
        if now - t0 >= exp.timeout_s:
            return BACKSTOP
        size = events.stat().st_size if events.exists() else 0
        if size != last_size:
            last_size, last_growth = size, now
        if size == 0:
            if now - t0 >= exp.stall_timeout_s:
                warn(f"no output after {exp.stall_timeout_s}s: VM never started pi")
                return DEAD
        elif pistream.last_event_is_generation(events):
            busy = backend.busy()
            if busy is None:
                if now - last_growth >= exp.stream_stall_s:
                    warn(f"assistant message mid-stream but no output for {exp.stream_stall_s}s")
                    return DEAD
            else:
                idle = 0 if busy else idle + 1
                if idle >= 3:
                    warn("assistant message mid-stream but the server is idle: stream died")
                    return DEAD
        else:
            idle = 0
        time.sleep(2)
    return DONE


class Sandboxes:
    """Tracks the live VM so an interrupt never leaves one running."""
    current = None

    @classmethod
    def remove(cls):
        if cls.current:
            msb_rm(cls.current)
            cls.current = None


def create_vm(cmd, guest_dir, secret):
    """Boot the VM. A credential is written into the guest dir only for the
    moment msb copies it into the VM, then removed from the host again."""
    key_file = guest_dir / "api_key"
    try:
        if secret:
            fd = os.open(key_file, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
            with os.fdopen(fd, "w") as f:
                f.write(secret)
        return subprocess.run(cmd).returncode == 0
    finally:
        key_file.unlink(missing_ok=True)


# Minutes to wait before each retry of a replicate whose provider answered HTTP 5xx
# (backends with retry_server_errors). After the last wait fails too, the run stops.
SERVER_ERROR_WAITS_MIN = (1, 2, 4, 8, 16, 32, 64)


def keep_discarded(stage, discard_dir, stem, reason, **facts):
    """Move what a discarded attempt left in stage/ (its event stream, pi's stderr) to
    discard_dir, named <stem>.<UTC start>.<reason>.<file>, with a .json of facts beside
    it, for debugging. Nothing reads discard_dir back: results.csv names every
    replicate's files, so a kept attempt can never pass for a result. Returns the
    base path, or None if the attempt left nothing."""
    files = sorted(p for p in stage.iterdir() if p.is_file()) if stage.is_dir() else []
    if discard_dir is None or not files:
        return None
    started = facts.get("started_utc", "").replace("-", "").replace(":", "") or \
        time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    discard_dir.mkdir(parents=True, exist_ok=True)
    base, n = discard_dir / f"{stem}.{started}.{reason}", 1
    while Path(f"{base}.json").exists():          # two attempts in the same second
        n += 1
        base = discard_dir / f"{stem}.{started}-{n}.{reason}"
    for p in files:
        shutil.move(p, f"{base}.{p.name.removeprefix('rep.')}")
    Path(f"{base}.json").write_text(json.dumps({"reason": reason, **facts}, indent=2) + "\n")
    return base


def run_replicate(exp, backend, guest_dir, with_mcp, prompt, stage, tag,
                  discard_dir=None, stem="rep"):
    """Returns (exit_code, duration_s, attempts). The event stream, if any,
    is left in stage/. A run that produced a pi session is kept as data
    whatever its exit code; only infrastructure failures are retried.
    A run with tools in which pi was offered no MCP tools (the MCP server was
    unreachable when it started) is an infrastructure failure too: it would
    pass for a run with tools while really being one without. If every
    attempt fails that way the run stops, recording nothing for it.
    So is a run that ended on an HTTP 5xx from a hosted provider (an outage, not
    the model): it is discarded and retried after SERVER_ERROR_WAITS_MIN, without
    using up an attempt, and if the last wait does not help either the run stops,
    recording nothing for it.
    Every discarded attempt that left files is kept in discard_dir (keep_discarded)."""
    rc, dur = 1, 0.0
    no_tools = 0
    server_waits = 0
    attempt = 0
    while attempt < exp.retries:
        attempt += 1
        shutil.rmtree(stage, ignore_errors=True)
        stage.mkdir(parents=True)
        # condition-blind name: the guest can read its hostname and /.msb metadata
        name = f"rep-{random.randrange(16**6):06x}-{os.getpid()}"
        if not wait_kvm():
            warn(f"{tag}: /dev/kvm unavailable for 2 minutes (attempt {attempt})")
            time.sleep(20)
            continue
        backend.before_replicate()
        log(f"{tag}: sandbox {name} (attempt {attempt}/{exp.retries})")
        t0 = time.monotonic()
        started_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        Sandboxes.current = name

        def discard(reason, **more):
            kept = keep_discarded(stage, discard_dir, stem, reason, attempt=attempt,
                                  sandbox=name, started_utc=started_utc,
                                  duration_s=round(time.monotonic() - t0, 1), **more)
            if kept:
                log(f"{tag}: kept the discarded attempt as {kept.name}.*")
        cmd = msb_create_cmd(name, exp, backend, guest_dir, with_mcp, prompt, stage)
        if not create_vm(cmd, guest_dir, backend.secret()):
            warn(f"{tag}: sandbox create failed")
            Sandboxes.remove()
            discard("create-failed")
            time.sleep(20)
            continue
        outcome = watch(stage, backend, exp)
        dur = time.monotonic() - t0
        Sandboxes.remove()      # always: a timed-out VM must not keep using the model
        ran = pistream.has_session(stage / "rep.jsonl")
        if ran and with_mcp and outcome in (DONE, BACKSTOP) \
                and not pistream.mcp_tools_offered(stage / "rep.jsonl"):
            no_tools += 1
            warn(f"{tag}: pi was offered no MCP tools (is the MCP server reachable?); "
                 f"discarding this attempt")
            discard("no-mcp-tools", outcome=outcome)
            time.sleep(60 * attempt)
            continue
        if outcome == DONE:
            try:
                rc = int((stage / "DONE").read_text().strip() or 1)
            except ValueError:
                rc = 1
            status = ran and backend.retry_server_errors \
                and pistream.server_error(pistream.parse_events(stage / "rep.jsonl"))
            if status:
                discard(f"http-{status}", exit_code=rc)
                if server_waits == len(SERVER_ERROR_WAITS_MIN):
                    shutil.rmtree(stage, ignore_errors=True)
                    die(f"{tag}: the provider still answers HTTP {status} after waits of "
                        f"{', '.join(map(str, SERVER_ERROR_WAITS_MIN))} minutes. Nothing was "
                        f"recorded for this replicate; rerun with --resume once it is back.")
                wait = SERVER_ERROR_WAITS_MIN[server_waits]
                server_waits += 1
                warn(f"{tag}: the provider answered HTTP {status}, a server error, not the "
                     f"model's; discarding this attempt and retrying in {wait} min")
                time.sleep(60 * wait)
                attempt -= 1        # an outage does not use up one of the attempts
                continue
            if ran:
                if rc != 0:
                    warn(f"{tag}: pi exited {rc}; keeping the result")
                return rc, dur, attempt
            warn(f"{tag}: infrastructure failure (exit {rc}, no session)")
            discard("no-session", exit_code=rc)
            time.sleep(5)
        elif outcome == BACKSTOP and ran:
            warn(f"{tag}: timed out after {exp.timeout_s}s; keeping the partial run")
            return 124, dur, attempt
        else:
            discard(f"{str(outcome).lower()}-no-session", outcome=str(outcome))
            time.sleep(10)
    if no_tools == exp.retries:
        shutil.rmtree(stage, ignore_errors=True)
        die(f"{tag}: pi was offered no MCP tools in {no_tools} attempts, so the MCP server "
            f"is probably down. Nothing was recorded for this replicate; rerun with --resume "
            f"once it is back.")
    return rc, dur, exp.retries


# --------------------------------------------------------------------------- run

ROW_COLS = ["experiment", "model", "question", "condition", "rep", "attempts",
            *pistream.METRIC_COLS, "upstream", "cost_usd"]


def plan(exp):
    """Replicate order. 'interleaved' (default) cycles question x condition
    within each replicate round, conditions in a seeded random order, so slow
    drift in the model backend or the MCP server hits every arm alike.
    'blocked' runs all replicates of one condition before the next."""
    rng = random.Random(exp.seed)
    tasks = []
    if exp.order == "blocked":
        for cond in exp.conditions:
            for qid, _ in exp.questions:
                tasks += [(r, qid, cond) for r in range(1, exp.replicates + 1)]
    else:
        for r in range(1, exp.replicates + 1):
            for qid, _ in exp.questions:
                conds = list(exp.conditions)
                rng.shuffle(conds)
                tasks += [(r, qid, c) for c in conds]
    return tasks


def _raise_interrupt(*_):
    raise KeyboardInterrupt


def append_row(path, row):
    """Append one result row under the file's own header, so a resumed run never
    writes rows that do not match it."""
    new = not path.exists() or path.stat().st_size == 0
    cols = ROW_COLS
    if not new:
        with open(path, newline="", encoding="utf-8") as f:
            cols = next(csv.reader(f), None) or ROW_COLS
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        if new:
            w.writeheader()
        w.writerow(row)


def load_run_settings(args):
    exp = load_experiment(args.experiment)
    model = load_model(args.model, getattr(args, "server", None))
    if getattr(args, "replicates", None):
        exp.replicates = args.replicates
    if getattr(args, "timeout_s", None):
        exp.timeout_s = args.timeout_s
    if getattr(args, "conditions", None):
        unknown = set(args.conditions) - set(exp.conditions)
        if unknown:
            die(f"unknown condition(s): {', '.join(sorted(unknown))}")
        exp.conditions = {c: exp.conditions[c] for c in args.conditions}
    if getattr(args, "questions", None):
        known = {q for q, _p in exp.questions}
        unknown = set(args.questions) - known
        if unknown:
            die(f"unknown question id(s): {', '.join(sorted(unknown))}")
        exp.questions = [(q, p) for q, p in exp.questions if q in args.questions]
    for spec in getattr(args, "mcp_url", None) or []:
        name, _, url = spec.partition("=")
        if name not in exp.mcp_servers or not urlparse(url).hostname:
            die(f"--mcp-url {spec!r}: expected NAME=URL with NAME one of "
                f"{', '.join(exp.mcp_servers) or '(none)'}")
        exp.mcp_servers = {**exp.mcp_servers, name: {**exp.mcp_servers[name], "url": url}}
    return exp, model, make_backend(model)


# Experiment fields that may change between sessions of one run without changing what
# a replicate measures (how many, in what order, how failures are retried).
RESUMABLE = {"replicates", "order", "seed", "retries", "pause_s", "stall_timeout_s",
             "stream_stall_s", "source", "pi_volume"}


TIMED_OUT = "124"     # results.csv exit_code of a replicate stopped at timeout_s


def timed_out(out):
    """(question, condition, rep) of every replicate in out/results.csv that hit the
    time limit."""
    path = out / "results.csv"
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return [(r["question"], r["condition"], r["rep"]) for r in csv.DictReader(f)
                if r.get("exit_code") == TIMED_OUT]


def raised_timeout(out, exp):
    """The time limit an existing run in `out` used, if `exp` raises it; else None.

    A higher limit changes nothing for a replicate that finished under the lower one, so
    a run may continue with it, but only once no replicate truncated by the old limit
    is left (cmd_run checks): those cells are cleared whole and run again."""
    path = out / "run.json"
    if not path.exists():
        return None
    before = (json.loads(path.read_text()).get("experiment") or {}).get("timeout_s")
    return before if before is not None and exp.timeout_s > before else None


def changed_settings(out, exp):
    """Settings of `exp` that differ from those an existing run in `out` started with:
    the tool budget, time limit, prompts, tools and so on. [] for a new run. A raised
    time limit is not listed: see raised_timeout."""
    path = out / "run.json"
    if not path.exists():
        return []
    manifest = json.loads(path.read_text())
    before = manifest.get("experiment") or {}
    now = json.loads(json.dumps({k: v for k, v in vars(exp).items() if k != "questions"}))
    changed = [k for k in now if k not in RESUMABLE and k in before and before[k] != now[k]]
    if "timeout_s" in changed and raised_timeout(out, exp) is not None:
        changed.remove("timeout_s")
    old_prompts = {q["id"]: q["prompt"] for q in manifest.get("questions", [])}
    changed += [f"prompt of {q}" for q, p in exp.questions if q in old_prompts and old_prompts[q] != p]
    return changed


def cmd_run(args):
    exp, model, backend = load_run_settings(args)
    dev = bool(getattr(args, "mcp_url", None))
    out = Path(args.out or HERE / "results" / ("dev" if dev else "") / exp.name / model.slug)
    tasks = plan(exp)
    prompts = dict(exp.questions)
    log(f"{exp.name} x {model.label} ({model.backend}): {len(exp.questions)} question(s) x "
        f"{len(exp.conditions)} condition(s) x {exp.replicates} replicate(s) = {len(tasks)} runs")
    log(f"output: {out}")

    if args.dry_run:
        with tempfile.TemporaryDirectory() as tmp:
            guests = build_guest_dirs(tmp, backend, exp)
            for cond, d in guests.items():
                print(f"\n--- /bench for condition {cond}: {sorted(p.name for p in d.iterdir())}"
                      + (" + api_key (copied in at boot, deleted by the guest)" if backend.secret() is not None else ""))
            print("\n--- models.json\n" + (guests[tasks[0][2]] / "models.json").read_text())
            r, qid, cond = tasks[0]
            cmd = msb_create_cmd("rep-XXXXXX", exp, backend, guests[cond],
                                 exp.conditions[cond], prompts[qid], out / ".stage")
            shown = re.sub(r" (?=--?[A-Za-z])", " \\\n    ", shlex.join(cmd))
            print("\n--- first sandbox:\n" + shown)
            print("\n--- order: " + ", ".join(f"{q}/{c}/{r}" for r, q, c in tasks[:8])
                  + (" ..." if len(tasks) > 8 else ""))
        return

    if (out / "results.csv").exists() and not args.resume:
        die(f"{out} already has results; pass --resume to continue it or --out for a new run")
    old = None      # the settings an existing run was started with
    if (out / "run.json").exists():
        old = json.loads((out / "run.json").read_text()).get("pi_model_entry")
    entry = backend.models_json()["providers"][backend.provider]["models"][0]
    changed = changed_settings(out, exp)
    if changed:
        die(f"{out} was run with different experiment settings ({', '.join(changed)}); "
            f"resuming would mix them in one table. Use a new --out.")
    old_limit = raised_timeout(out, exp)
    if old_limit is not None:
        cut = timed_out(out)
        if cut:
            cells = sorted({f"{q}/{c}" for q, c, _ in cut})
            die(f"{out} ran with a {old_limit}s limit and {len(cut)} replicate(s) hit it, in "
                f"{', '.join(cells)}. Raising the limit to {exp.timeout_s}s would keep those "
                f"truncated runs. Set the cells aside whole first (bench.py clear {out} "
                f"{' '.join(cells)}), so their reruns are not compared with the fast "
                f"replicates the old limit let through.")
        log(f"time limit raised from {old_limit}s to {exp.timeout_s}s; no replicate kept "
            f"here hit the old one")
    if old not in (None, entry):
        die(f"{out} was run with different model settings (sampling, limits or routing); "
            f"resuming would mix them in one table. Use a new --out.\n"
            f"  before: {json.dumps(old, sort_keys=True)}\n"
            f"  now:    {json.dumps(entry, sort_keys=True)}")
    ensure_kvm_group()
    for p in preflight(exp, backend):
        die(p)
    out.mkdir(parents=True, exist_ok=True)
    identity = backend.identity()
    log(f"backend reports: {json.dumps(identity)[:400]}")

    manifest_path = out / "run.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    manifest.setdefault("sessions", []).append({
        "started": now_utc(), "timeout_s": exp.timeout_s,
        **({"timeout_raised_from": old_limit} if old_limit is not None else {}),
        "backend_identity": identity, "msb": msb_version(),
        "pi": json.loads((PI_DIR / "package.json").read_text())["dependencies"],
    })
    manifest.update({
        "experiment": {k: v for k, v in vars(exp).items() if k != "questions"},
        "questions": [{"id": q, "prompt": p} for q, p in exp.questions],
        "model": {k: v for k, v in vars(model).items() if k != "server"},
        # the pi model entry as sent to the VM; the provider block (server
        # address, key reference) is left out so results can be published as-is
        "pi_model_entry": backend.models_json()["providers"][backend.provider]["models"][0],
    })
    manifest_path.write_text(json.dumps(manifest, indent=2))

    csv_path = out / "results.csv"
    stage = out / ".stage"
    signal.signal(signal.SIGTERM, _raise_interrupt)
    with tempfile.TemporaryDirectory(prefix="bench-guest-") as tmp:
        guests = build_guest_dirs(tmp, backend, exp)
        try:
            for n, (r, qid, cond) in enumerate(tasks, 1):
                rep = f"{r:03d}"
                dest = out / qid / cond
                events = dest / f"rep_{rep}.jsonl"
                if events.exists() and events.stat().st_size:
                    continue      # --resume: already done
                dest.mkdir(parents=True, exist_ok=True)
                tag = f"[{n}/{len(tasks)}] {qid} {cond} rep {rep}"
                rc, dur, attempts = run_replicate(exp, backend, guests[cond],
                                                  exp.conditions[cond], prompts[qid], stage, tag,
                                                  out / "discarded" / qid / cond, f"rep_{rep}")
                for name in ("rep.jsonl", "rep.stderr"):
                    src, dst = stage / name, dest / name.replace("rep.", f"rep_{rep}.")
                    if src.exists():
                        shutil.move(src, dst)
                    else:
                        dst.touch()
                shutil.rmtree(stage, ignore_errors=True)

                stderr_lines = (dest / f"rep_{rep}.stderr").read_text(errors="replace").strip().splitlines()
                run = pistream.parse_events(events)
                m = pistream.metrics(run, rc, dur, stderr_lines[-1] if stderr_lines else "")
                errors = m["error"] + "\n" + "\n".join(stderr_lines[-20:])
                if m["status"] != "ok" and QUOTA_RE.search(errors):
                    # The account ran out, not the model: this is not data. It is kept
                    # under discarded/ for debugging, where nothing reads it as a result.
                    stage.mkdir(parents=True, exist_ok=True)
                    for name in (f"rep_{rep}.jsonl", f"rep_{rep}.stderr", f"rep_{rep}.md"):
                        if (dest / name).exists():
                            shutil.move(dest / name, stage / name.replace(f"rep_{rep}.", "rep."))
                    keep_discarded(stage, out / "discarded" / qid / cond, f"rep_{rep}", "quota",
                                   error=m["error"][:500])
                    shutil.rmtree(stage, ignore_errors=True)
                    die(f"{tag}: refused for quota or rate limit ({m['error'][:200]}). This "
                        f"replicate was discarded; rerun with --resume after the limit resets.")
                m.update(backend.describe_replicate(run))
                pistream.write_markdown(dest / f"rep_{rep}.md", f"{qid} / {cond} / rep {rep}", run, m)
                append_row(csv_path, {"experiment": exp.name, "model": model.label, "question": qid,
                                      "condition": cond, "rep": rep, "attempts": attempts, **m})
                log(f"{tag}: {m['status']} in {m['duration_s']:.0f}s, {m['tool_calls']} tool call(s), "
                    f"{m['output_tokens']} output tokens"
                    + (f", via {m['upstream']} ${m['cost_usd']}" if m.get("upstream") else "")
                    + (f", answer: {m['final_answer']}" if m["final_answer"] else ""))
                backend.after_replicate(m, tag)
                time.sleep(exp.pause_s)
        except KeyboardInterrupt:
            warn("interrupted; removing the running sandbox. Resume with --resume.")
            Sandboxes.remove()
            sys.exit(130)
        finally:
            Sandboxes.remove()

    manifest = json.loads(manifest_path.read_text())
    manifest["sessions"][-1]["finished"] = now_utc()
    manifest_path.write_text(json.dumps(manifest, indent=2))
    report(csv_path)


def clear_cells(out, cells, stamp=None):
    """Set whole question x condition cells of a run aside, so that `run --resume` runs
    them again: their replicate files move to out/cleared/<stamp>/<question>/<condition>/
    and their rows leave results.csv (the full results.csv is kept beside them). Nothing
    is deleted. Returns the folder they went to."""
    rows_path = out / "results.csv"
    with open(rows_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        cols, rows = reader.fieldnames, list(reader)
    pairs = []
    for cell in cells:
        q, _, c = cell.partition("/")
        if not (out / q / c).is_dir():
            die(f"{out}: no {q}/{c} (expected QUESTION/CONDITION, e.g. H-5/with-mcp)")
        pairs.append((q, c))
    dest = out / "cleared" / (stamp or datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"))
    if dest.exists():
        die(f"{dest} already exists")
    dest.mkdir(parents=True)
    shutil.copy2(rows_path, dest / "results.csv")
    for q, c in pairs:
        (dest / q / c).mkdir(parents=True)
        for f in sorted((out / q / c).glob("rep_*")):
            shutil.move(f, dest / q / c / f.name)
    gone = set(pairs)
    kept = [r for r in rows if (r["question"], r["condition"]) not in gone]
    tmp = rows_path.with_suffix(".csv.tmp")
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(kept)
    tmp.replace(rows_path)
    (dest / "CLEARED.txt").write_text(
        f"cleared {now_utc()}: {' '.join(f'{q}/{c}' for q, c in pairs)}; "
        f"{len(rows) - len(kept)} row(s) left results.csv (the full file is here).\n"
        f"To undo: move these folders' rep_* files back and restore this results.csv.\n")
    return dest


def cmd_clear(args):
    out = Path(args.results)
    dest = clear_cells(out, args.cells)
    log(f"set {', '.join(args.cells)} aside in {dest}; run with --resume to run them again")


# --------------------------------------------------------------------------- check / report / stage

def msb_version():
    r = subprocess.run(["msb", "--version"], capture_output=True, text=True)
    return r.stdout.strip()


def preflight(exp, backend):
    problems = []
    if not shutil.which("msb"):
        problems.append("msb is not on PATH")
    else:
        vols = subprocess.run(["msb", "volume", "list"], capture_output=True, text=True).stdout
        if not re.search(rf"^{re.escape(exp.pi_volume)}\s", vols, re.M):
            problems.append(f"msb volume '{exp.pi_volume}' not found: run `bench.py stage`")
    if not kvm_ready():
        problems.append("/dev/kvm is not readable and writable by this user")
    for name, srv in exp.mcp_servers.items():
        u = urlparse(srv["url"])
        if is_loopback(u.hostname):
            if u.scheme == "https":
                problems.append(f"MCP server {name}: a server on this machine must be plain "
                                f"http (the VMs reach it as {GUEST_HOST_ALIAS})")
                continue
            try:
                urllib.request.urlopen(srv["url"], timeout=5)
            except urllib.error.HTTPError:
                pass                       # it answered: an MCP endpoint refuses a bare GET
            except OSError as e:
                problems.append(f"MCP server {name} not reachable at {srv['url']} ({e})")
    return problems + backend.problems()


def cmd_check(args):
    exp, model, backend = load_run_settings(args)
    log(f"experiment {exp.name}: {len(exp.questions)} question(s), conditions "
        f"{', '.join(f'{c} (mcp={m})' for c, m in exp.conditions.items())}, {exp.replicates} replicate(s)")
    log(f"model {model.label} via {model.backend}: sampling {model.sampling or 'backend defaults'}"
        + (f", thinking {model.thinking}" if model.thinking else ""))
    problems = preflight(exp, backend)
    for p in problems:
        warn(p)
    ident = backend.identity()
    for e in ident.pop("endpoints", []):
        log(f"  endpoint: {e['provider_name']:<18} tag={e['tag']:<28} quant={e['quantization']}")
    log(f"backend reports: {json.dumps(ident)}")
    log("all checks passed" if not problems else f"{len(problems)} problem(s) above")
    sys.exit(1 if problems else 0)


def report(csv_path):
    rows = list(csv.DictReader(open(csv_path, encoding="utf-8")))
    groups = {}
    for r in rows:
        groups.setdefault((r.get("question", "-"), r["condition"]), []).append(r)

    def mean(rs, key):
        vals = [float(r.get(key) or 0) for r in rs]
        return statistics.mean(vals) if vals else 0

    print(f"\n{'question':<28} {'condition':<12} {'n':>4} {'ok':>4} {'dur_s':>7} "
          f"{'tools':>6} {'mcp':>5} {'out_tok':>8} {'bounce':>6} {'cost$':>8}")
    for (q, c), rs in sorted(groups.items()):
        print(f"{q[:28]:<28} {c[:12]:<12} {len(rs):>4} {sum(r['status'] == 'ok' for r in rs):>4} "
              f"{mean(rs, 'duration_s'):>7.0f} {mean(rs, 'tool_calls'):>6.1f} "
              f"{mean(rs, 'mcp_tool_calls'):>5.1f} {mean(rs, 'output_tokens'):>8.0f} "
              f"{sum(int(r.get('bounces') or 0) > 0 for r in rs):>6} "
              f"{sum(float(r.get('cost_usd') or 0) for r in rs):>8.3f}")
    unknown = re.compile(r"^\d+ unknown$")
    for col in ("response_model", "upstream"):
        seen = {v for r in rows for v in (r.get(col) or "").split(";") if v and not unknown.match(v)}
        if len(seen) > 1:
            warn(f"rows were served by more than one {col.replace('_', ' ')}: {sorted(seen)}")
    lost = sum(int(v.split()[0]) for r in rows for v in (r.get("upstream") or "").split(";")
               if unknown.match(v))
    if lost:
        warn(f"OpenRouter never reported the provider and cost of {lost} request(s); "
             f"cost_usd is missing those")


def cmd_report(args):
    path = Path(args.results)
    report(path / "results.csv" if path.is_dir() else path)


def cmd_stage(args):
    """Install the pinned pi release (pi/package-lock.json) into the named msb
    volume the VMs mount at /payload. Only needed once per pi version."""
    if not (PI_DIR / "node_modules").exists() or args.reinstall:
        log("installing pi from pi/package-lock.json (npm ci)")
        subprocess.run(["npm", "ci", "--prefix", str(PI_DIR), "--no-audit", "--no-fund"], check=True)
    vols = subprocess.run(["msb", "volume", "list"], capture_output=True, text=True).stdout
    if not re.search(rf"^{re.escape(args.volume)}\s", vols, re.M):
        subprocess.run(["msb", "volume", "create", "--name", args.volume], check=True)
    name = "bench-stage"
    log(f"copying pi into volume '{args.volume}' (replaces its pi-release/)")
    subprocess.run(["msb", "create", "--name", name, "--replace", "-q",
                    "--copy-dir", f"{PI_DIR}:/stage",
                    "--mount-named", f"{args.volume}:/payload", "node:24-alpine"], check=True)
    try:
        subprocess.run(["msb", "exec", name, "--", "sh", "-c",
                        "rm -rf /payload/pi-release && mkdir -p /payload/pi-release "
                        "&& cp -a /stage/. /payload/pi-release/ "
                        "&& test -f /payload/pi-release/node_modules/@earendil-works/"
                        "pi-coding-agent/dist/bundle/cli.js"], check=True)
    finally:
        msb_rm(name)
    log("staged")


def cmd_upstream(args):
    """Look up, after the fact, the provider and cost of every request in a results
    directory, including those whose stats were not ready during the run. Answers are
    kept in <results>/upstream.json; results.csv is not changed."""
    out = Path(args.results)
    manifest = json.loads((out / "run.json").read_text())
    model = Model(**{k: v for k, v in manifest["model"].items() if k in Model.__dataclass_fields__})
    if model.backend != "openrouter":
        die("upstream applies to OpenRouter runs only")
    backend = OpenRouter(model)
    if not backend.key():
        die(f"environment variable {model.api_key_env} is not set")
    cache_path = out / "upstream.json"
    cache = json.loads(cache_path.read_text()) if cache_path.exists() else {}
    with open(out / "results.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    ids = []
    for r in rows:
        run = pistream.parse_events(out / r["question"] / r["condition"] / f"rep_{r['rep']}.jsonl")
        ids += [(r, g) for g in run["response_ids"]]
    todo = [g for _r, g in ids if g not in cache]
    log(f"{len(ids)} request(s) in {len(rows)} replicate(s); looking up {len(todo)}")
    errors = Counter()
    for n, gen_id in enumerate(todo, 1):
        try:
            provider, cost = backend.generation(gen_id)
            cache[gen_id] = {"provider": provider, "cost_usd": cost}
        except urllib.error.HTTPError as e:
            errors[f"HTTP {e.code}"] += 1
        except (OSError, ValueError) as e:
            errors[type(e).__name__] += 1
        if n % 50 == 0:
            cache_path.write_text(json.dumps(cache, indent=1, sort_keys=True))
        time.sleep(0.2)
    cache_path.write_text(json.dumps(cache, indent=1, sort_keys=True))
    providers = Counter(cache[g]["provider"] for _r, g in ids if g in cache)
    missing = sum(1 for _r, g in ids if g not in cache)
    cost = sum(cache[g]["cost_usd"] for _r, g in ids if g in cache)
    log(f"providers: {dict(providers)}; {missing} request(s) still unknown"
        + (f" ({dict(errors)})" if errors else "") + f"; total cost ${cost:.4f}")
    if len(providers) > 1:
        main_one = providers.most_common(1)[0][0]
        bad = sorted({f"{r['question']}/{r['condition']}/{r['rep']}" for r, g in ids
                      if g in cache and cache[g]["provider"] != main_one})
        warn(f"more than one provider served this run; replicates off {main_one}: {bad}")
        sys.exit(1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p):
        p.add_argument("experiment", help="experiments/*.toml")
        p.add_argument("--model", required=True, help="models/*.toml")
        p.add_argument("--server", help="llama.cpp server URL (overrides BENCH_SERVER_URL and the model file)")
        p.add_argument("--mcp-url", action="append", metavar="NAME=URL",
                       help="replace one [mcp.servers] entry's URL, e.g. legumista=http://"
                            "127.0.0.1:8765/mcp for a local build (repeatable). Such runs "
                            "default to results/dev/, never mixing with the real ones.")
        p.add_argument("-q", "--questions", nargs="+", metavar="ID",
                       help="run only these question ids")

    p = sub.add_parser("check", help="validate config and environment")
    common(p)
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("run", help="run an experiment against a model")
    common(p)
    p.add_argument("-n", "--replicates", type=int, help="override the replicate count")
    p.add_argument("-c", "--conditions", nargs="+", help="run only these conditions")
    p.add_argument("-o", "--out", help="output directory (default results/<experiment>/<model>)")
    p.add_argument("--resume", action="store_true", help="continue a run, skipping finished replicates")
    p.add_argument("--timeout-s", type=int, metavar="S",
                   help="override the experiment's time limit per replicate; a run may be "
                        "resumed with a higher one once no replicate that hit the old one is kept")
    p.add_argument("--dry-run", action="store_true", help="print the plan and first VM command, run nothing")
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("clear", help="set whole question x condition cells aside to run again")
    p.add_argument("results")
    p.add_argument("cells", nargs="+", metavar="QUESTION/CONDITION")
    p.set_defaults(func=cmd_clear)

    p = sub.add_parser("report", help="summarise a results directory")
    p.add_argument("results")
    p.set_defaults(func=cmd_report)

    p = sub.add_parser("upstream", help="verify the provider and cost of every request (OpenRouter)")
    p.add_argument("results")
    p.set_defaults(func=cmd_upstream)

    p = sub.add_parser("stage", help="install pinned pi into the msb volume")
    p.add_argument("--volume", default="pi-payload")
    p.add_argument("--reinstall", action="store_true", help="re-run npm ci first")
    p.set_defaults(func=cmd_stage)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
