![Image of Legumista mascot "Beanie" lifting weights](./bean-bench.png)
# Bean Bench

Bean Bench is a benchmark suite for evaluating LLM intelligence on [Fabaceae](https://en.wikipedia.org/wiki/Fabaceae), with a focus on genetics and genomics. Models are tested in isolation (no web retrieval or other tool calling) as well as with the [Legumista MCP server](https://github.com/legumeinfo/legumista).

## Question sets

| Set | Questions | What it tests |
|---|---|---|
| `easy-v1` | 10 | A well-known cloned legume gene: one fact from the literature, one gene ID from a single lookup |
| `hard-v1` | 8 | Multi-step lookups with distractors, reading a sequence against a misleading description, aggregating a table, and a false premise |

Each runs 10 replicates per question, with and without Legumista. `QUESTIONS.md` lists
every question and its answer; `docs/question-design.md` records how each was built and
checked. The prompts are in `prompts/`, the keys in `analysis/*-keys.json`. Keys never
enter the VM.

## Results (v1)

![Accuracy without and with Legumista, per model, for the easy and hard questions](docs/figures/A-dumbbell.png)

![Correct, declined and wrong answers per model and condition](docs/figures/B-outcomes.png)

![Correct replicates out of 10 for every question, model and condition](docs/figures/C-per-question.png)

## How a run works

The same questions are asked many times, with and without tool access to the
[Legumista](https://github.com/legumeinfo/legumista) MCP server for the Legume
Information System (LIS). Every replicate runs in its own fresh microVM, so the
replicates are independent and the conditions differ only in the tools the model is
given.

- **Agent harness:** [pi](https://pi.dev) 1.4.0, pinned in `pi/package-lock.json`, run once per replicate
  (`pi -p --mode json --no-session --no-context-files`).
- **Models:** your own OpenAI-compatible server (vLLM, SGLang, Ollama, LM Studio, [llama.cpp](https://github.com/ggml-org/llama.cpp), ...; see *Local servers* below), or a hosted model through [OpenRouter](https://openrouter.ai) (see *Hosted models* below).
- **Isolation:** [microsandbox](https://github.com/microsandbox/microsandbox) (`msb` 0.7.11), with a KVM microVM per replicate.

## What makes a replicate independent

| | |
|---|---|
| Fresh VM | Each replicate boots a new VM from `node:24-alpine`. Nothing persists between replicates. |
| Network allowlist | The VM can reach DNS and the model backend (one port of your server, or `openrouter.ai`). **Only MCP conditions** can also reach the MCP server, so a no-MCP model cannot reach it even with a hand-written HTTP client. Every other destination is blocked. |
| Same instructions | The same system prompt (`prompts/system.md`) and the same pi flags are used in every condition. No-MCP runs declare no tools at all (`--no-tools`). MCP runs declare only `[mcp] allow_tools`. |
| Condition-blind VM | The VM name, hostname and files are identical across conditions, except that `/bench/mcp.json` exists only in MCP conditions. |
| No shared context | With the `llama.cpp` backend, every KV slot is erased before each attempt of each replicate, so every replicate starts from an empty cache. This needs `llama-server --slot-save-path DIR --cache-ram 0`: the RAM prompt cache (on by default) survives an erase. `check` tests this, the run stops if an erase fails, and it stops if a replicate's first request reports reused prompt tokens (`first_cached_tokens`). |
| Interleaved order | By default, conditions alternate within each replicate round, in a seeded random order. Drift in the server or the MCP backend over a long run therefore affects every arm alike. |
| Same limits | A tool budget (60 calls in hard-v1) applies (later calls are refused with an instruction to answer). There is a hard time limit per replicate. Both apply identically everywhere. |

Two small pi extensions in `guest/extensions/` enforce these limits:
- `tool-budget.js` caps the number of tool calls.
- `markup-bounce.js` handles models that write a tool call out as plain text, which can never run. It sends at most two neutral "answer directly" notices. This applies in every condition, and the count is recorded as `bounces`.

## Requirements

- Linux with KVM (`/dev/kvm`), and your user in the `kvm` group.
- `msb` 0.7.11 on your PATH.
- Python 3.11 or later (standard library only).
- Node 22.19 or later with npm, used once by `bench.py stage`.
- A running OpenAI-compatible server (on this machine or one the VMs can reach), or an OpenRouter API key.

## Setup (once per pi version)

```sh
./bench.py stage          # npm ci from pi/package-lock.json, then copy pi into the msb volume "pi-payload"
```

## Running

```sh
export BENCH_SERVER_URL=http://my-gpu-host:8080      # keeps the address out of the config files
./bench.py check experiments/easy-v1.toml --model models/<model>.toml
./bench.py run   experiments/easy-v1.toml --model models/<model>.toml --dry-run
./smoke.sh models/<model>.toml experiments/easy-v1.toml         # one replicate of each question, into results/smoke/
./bench.py run   experiments/easy-v1.toml --model models/<model>.toml            # the full run
./bench.py run   experiments/easy-v1.toml --model models/<model>.toml --resume   # after an interruption
./bench.py report results/easy-v1/<label>
python3 analysis/grade_hard.py results/easy-v1/*      # keys follow the experiment: analysis/easy-v1-keys.json
python3 analysis/grade_hard.py results/hard-v1/*      # and analysis/hard-v1-keys.json
```

**When a slow model hits the time limit** (`timeout_s`; `exit_code` 124 in `results.csv`), a run may continue with a higher one, since a replicate that finished under the lower limit would have finished the same way. Set every question x condition cell that had a timeout aside whole, then resume with the new limit:

```sh
./bench.py clear results/hard-v1/<label> H-5/with-mcp H-6/with-mcp     # to <run>/cleared/<time>/, nothing deleted
./bench.py run   experiments/hard-v1.toml --model models/<model>.toml --resume --timeout-s 7200
```

Rerunning only the timed-out replicates would replace the slowest draws with fresh ones, more likely fast, and bias the cell. `run` refuses a higher limit while any timed-out replicate is left, and always refuses a lower one. Every later `--resume` of that run needs the same `--timeout-s`; `run.json` records each session's limit.

**Smoke test a new model** before its full run: `./smoke.sh models/<model>.toml` runs `check`, one replicate of every question in both conditions (into `results/smoke/<experiment>/<model file>`, apart from full runs), `upstream` for OpenRouter models, and the grader.

**Adding a local model:** load it on your server, copy `models/local-qwen4-35b-a3b.toml` or `models/local-nemotron-3.5-lightning-30b-a3b.toml` (llama.cpp, with the server reset before every replicate), and change `label`, the context and token limits, and `[sampling]`. For any other OpenAI-compatible server, see below. Results go to `results/<experiment>/<label>/`. Each row records the model that actually answered (`response_model`), and `report` warns if more than one did.

## Local servers (any OpenAI-compatible endpoint)

`backend = "openai"` runs a model on your own server: vLLM, SGLang, Ollama, LM Studio, llama.cpp, llama-swap or anything else that serves `/v1/chat/completions`. Copy a local model file, then set `backend = "openai"`, `label`, `model_id` (exactly as the server lists it in `/v1/models`), the limits and `[sampling]`, and drop its llama.cpp `[compat]` table (the `openai` backend has its own defaults, below). Add `api_key_env` if the server was started with an API key.

```sh
export BENCH_SERVER_URL=http://localhost:8000/v1     # with or without /v1
./bench.py check experiments/hard-v1.toml --model models/<model>.toml
./smoke.sh models/<model>.toml
```

- **A server on this machine** (`localhost` or `127.0.0.1`) is fine, and it can stay bound to loopback. The VMs reach it as `host.microsandbox.internal`, and their rule opens that one port of the host and nothing else. It must be plain http. **A server elsewhere** is reached at its pinned IPv4 address, as for llama.cpp.
- **`check` tests what a run needs.** It confirms that the server lists `model_id`. It sends one small request with a tool attached, which fails if the server has no tool calling (vLLM needs `--enable-auto-tool-choice --tool-call-parser ...`). It also warns when the server gives the model less context than `context_window`. Ollama's default context is only a few thousand tokens: set `OLLAMA_CONTEXT_LENGTH`.
- **What pi sends.** The system prompt goes as role `system` (pi's default for an unknown URL is OpenAI's `developer`, which many chat templates reject or drop), the limit as `max_tokens`, and `[sampling]` as given. A `[compat]` table in the model file overrides any of pi's openai-completions options; `bench.py` refuses keys pi does not know. Servers ignore sampling names they do not know without saying so, so check the server's documentation. Ollama's OpenAI endpoint drops `top_k`, `min_p` and `repetition_penalty` (`check` warns).
- **A reasoning model needs the server to separate its thinking** (vLLM: `--reasoning-parser`), or the thinking text lands in the answer the grader reads.
- **Precision is yours to record.** OpenRouter runs pin a quantization in `[routing]`. For a local run, put it in `label` (`...-bf16-local`, `...-Q8_0-local`), because results are filed under the label. `run.json` records what the server reports about itself: the server kind and version, its entry for the model (paths cut to file names), the context length, and for Ollama, LM Studio and llama.cpp the quantization or model file. It never records the address.
- **Stalls.** On vLLM, SGLang and llama.cpp, a stream that stops is detected by asking the server whether it is still generating. Elsewhere it is "no new output for `stream_stall_s`" (300 s). Slow hardware can take longer than that to read a long prompt before the first token: raise `stream_stall_s` in the experiment's `[limits]` (a run can resume with a changed value).
- **No cost or upstream columns.** `cost_usd` stays empty and `bench.py upstream` does not apply. Requests are stateless, so a server's prefix cache affects only speed. Only the `llama.cpp` backend resets the server between replicates.

## Hosted models (OpenRouter)

```sh
read -rs OPENROUTER_API_KEY && export OPENROUTER_API_KEY   # paste the key; it is not echoed or saved in shell history
./bench.py check experiments/easy-v1.toml --model models/or-deepseek-v4.1-flash-1017-fp8.toml        # key valid? provider pinned? lists endpoints
./smoke.sh models/or-deepseek-v4.1-flash-1017-fp8.toml experiments/easy-v1.toml
./bench.py run   experiments/easy-v1.toml --model models/or-deepseek-v4.1-flash-1017-fp8.toml
```

A model file with `backend = "openrouter"` names the OpenRouter model (`model_id`) and the environment variable that holds the key (`api_key_env`, default `OPENROUTER_API_KEY`). See `models/or-*.toml`.

- **Pin the upstream provider.** OpenRouter routes each request to one of several hosts, and they often run different quantizations. For example, DeepSeek V4.1 Flash has about 50 endpoints running fp4, mxfp4, fp8 or an unstated quantization. `[routing]` is passed to OpenRouter as provider preferences. Set `order` to one provider, `allow_fallbacks = false`, and `quantizations` if the provider offers several. `bench.py check` lists the endpoints and fails if the pinned provider is not among the tool-capable ones. Prefer dated model ids (`...-1017`) over aliases that move.
- **Privacy defaults.** bench.py adds `data_collection = "deny"` (only providers that do not store or train on prompts) and `require_parameters = true` (only providers that honour tools and sampling settings), unless `[routing]` overrides them.
- **Verified per replicate.** After each replicate, bench.py asks OpenRouter which provider served every request and what it cost. The answers go into the `upstream` and `cost_usd` columns. If `upstream` ever shows more than one provider, the pin did not hold. OpenRouter's statistics are sometimes not ready during the run, and those requests show as `N unknown`. Afterwards, `./bench.py upstream results/<experiment>/<model>` looks up every request and writes `upstream.json` beside the results. It exits with an error if more than one provider served the run.
- **The key.** It is read from the host environment. It reaches the VM as a file (mode 600) that exists on the host only while msb copies it in, and the guest loads it into an environment variable and deletes it. It never appears on a command line, in `models.json`, in `run.json` or in results. The model cannot read it, because no condition gives it file or shell tools.
- **Network.** The VM may reach `openrouter.ai` by name only. Its IP is not pinned, because OpenRouter sits behind Cloudflare and allowing a Cloudflare edge IP would open every site that edge serves, including the MCP server.
- **A test request before every run.** `check` and `run` send one 16-token request with the real routing preferences, so a model whose providers all fail them (most often the data policy, on free models) fails before the first VM boots, not 320 times.
- **Free models (`:free`).** OpenRouter caps them at 20 requests a minute and 50 a day (1000 a day once 10 credits have been bought), and every turn is a request. `check` prints today's counter. A replicate refused for quota, rate or credit is discarded, not kept as data, and the run stops: continue it with `--resume`. Prefer the paid variant for full runs (`models/or-nemotron-3.5-super-vl.toml`).
- **Differences from local runs.** KV-cache erasing does not apply. The stalled-stream check uses "no new output for `stream_stall_s` (default 300 s)" instead of asking the server whether it is busy. pi retries rate-limit errors (HTTP 429) on its own.
- **Provider outages.** pi retries a failed request a few times within seconds, then gives up. A replicate that ends on an HTTP 5xx (for example DeepInfra's `502 Provider returned error`) measured the provider, not the model. It is discarded and run again from the start after 1, 2, 4, 8, 16, 32 and then 64 minutes, without using up one of the experiment's `retries`. If it still fails after the last wait, nothing is recorded for it and the run stops; continue with `--resume`. Local servers are exempt: llama-server also answers 500 for things the model caused, such as a tool call it cannot parse, and those are data.

**Adding questions:** in an experiment file, `questions` can be one `.txt` file (one question, whose id is the file name) or a `.jsonl` file with one `{"id": "...", "prompt": "..."}` per line. It can also be a list of either. The harness extracts a `FINAL ANSWER` value into `final_answer` for inspection. The grader reads the transcript to validate the terminal answer record.

## Output

```
results/<experiment>/<model label>/
  run.json                       settings, questions, pi model entry, backend identity, pi and msb versions
  results.csv                    one row per replicate (columns below)
  <question>/<condition>/
    rep_001.jsonl                pi's full event stream (the primary record)
    rep_001.stderr
    rep_001.md                   readable transcript: tool calls, thinking, response
  discarded/<question>/<condition>/
    rep_001.<UTC start>.<reason>.jsonl, .stderr, .DONE, .json
                                 attempts that were not kept as results, for debugging
```

**Discarded attempts.** An attempt that is thrown away and retried is moved to `discarded/`
instead of deleted, with a `.json` of facts beside it (reason, attempt number, sandbox name,
UTC start time, duration). The reasons are `no-mcp-tools` (pi started without the MCP
server's tools), `http-5xx` (a hosted provider's outage), `no-session` and
`dead-no-session`/`backstop-no-session` (the VM never produced a pi session),
`create-failed`, and `quota` (a run refused for quota or rate limit). Nothing reads
`discarded/` back: `results.csv` names every replicate's files, so a discarded attempt can
never be graded or counted. To match a `no-mcp-tools` attempt with the MCP server's own
log, use its start time and the server's `[req]` lines.

`results.csv` has these columns:

| Column | Meaning |
|---|---|
| `experiment`, `model`, `question`, `condition`, `rep` | What was run. |
| `response_model`, `thinking_level` | The model that actually answered, as reported in each response, and pi's thinking level. |
| `upstream`, `cost_usd` | OpenRouter only: the provider(s) that served the replicate, and its total cost. |
| `attempts` | Number of tries the replicate took. Only infrastructure failures are retried. |
| `status` | `ok` = exit code 0, a text answer, and not aborted. |
| `tool_calls`, `mcp_tool_calls`, `tool_errors` | Tool use. |
| `bounces` | How many "answer directly" notices were sent (see `markup-bounce.js` above). |
| `first_input_tokens` | Size of the first prompt, including cached tokens. |
| `first_cached_tokens` | Prompt tokens the server took from its cache on the first request (blank in files from before 2026-12-06). It must be 0 on llama.cpp; on OpenRouter, provider caching makes it nonzero and harmless. |
| `total_input_tokens` | Prompt tokens across all turns, including cached tokens. |
| `output_tokens` | Tokens generated. |
| `duration_s` | Wall-clock time per replicate. |
| `final_answer` | The last `FINAL ANSWER:` line, if the prompt asked for one. |

A replicate in which pi started a session is always kept as data, even if it errored or hit the time limit (exit code 124). Only failures where pi never started are retried.

`run.json` leaves out the server address and any credential reference, so a results directory can be published as it is.

## Layout

```
bench.py              host orchestrator: check / run / clear / report / upstream / stage
smoke.sh              one-replicate smoke test of a model: check, run, upstream, grade
test_bench.py         tests for bench.py's resume rules (python3 -m pytest test_bench.py)
pistream.py           parses pi JSON event streams into metrics and transcripts
guest/                copied into every VM at /bench (run-replicate.sh is PID 1)
pi/                   pinned pi version (package.json and package-lock.json)
experiments/*.toml    questions, conditions, replicates, MCP allowlist, limits, VM size
models/*.toml         one per model: label, context size, sampling
prompts/              system prompt and questions
analysis/             grader (grade_hard.py), answer keys, tests, leak check (check_leaks.py), poster figures
docs/                 question design and provenance (question-design.md)
QUESTIONS.md          every question with its answer
results/              run output (the bean-bench-results submodule)
```

## Grading

`analysis/grade_hard.py` grades Easy and Hard alike (`final-answer-v1`). It grades one
terminal `FINAL ANSWER:` record from the stored transcript using the question's typed key.
A correct answer scores +1, a decline scores 0, and a wrong answer scores −1 by default.
The same rules apply in both arms. Explanations and tool traces are available for
qualitative review. The output CSV includes the scoring version, transcript hash, reason
code, and tool provenance. See [the answer contract](QUESTIONS.md#grading).

```sh
python3 analysis/grade_hard.py results/easy-v1/<model> -o graded-easy.csv
python3 analysis/grade_hard.py results/hard-v1/<model> -o graded-hard.csv
python3 analysis/poster_figures.py -o figures/ graded-*.csv
```

A run is the replicates in its question folders (`E-1/no-mcp/rep_001.jsonl`, ...), and the
grader stops if `results.csv` lists a different set. Identifiers in a reply that appear in
neither the question nor any tool reply are listed in the `unsupported` column as a
diagnostic; they never change a grade.

**Where answers came from.** For every with-tools answer, `graded.csv`'s `answer_sources`
column names, per gene ID on the answer line, the first tool reply that contained it and,
for `mine_gene_symbol`, the evidence behind it (curated symbol, mine symbol record, or
identifier lookup only), plus whether the ID is in the key. The report ends with a table
of these routes. It shows which tool routes lead models to right answers and which to
wrong ones: an ID that only a synonym supports and that is not in the key is the
opposite failure to a missed answer. "the question" and "no tool reply" mark IDs no tool
supplied.

## Testing a local Legumista build

To measure a Legumista change before it is deployed, run a local build and point the MCP
conditions at it. Results go to `results/dev/`, never mixed with real runs.

```sh
docker build -t legumista:dev ~/git/legumista          # the working tree, uncommitted changes included
docker run -d --name legumista-dev --read-only \
    --tmpfs /tmp:size=512m,mode=1777 --tmpfs /work:size=1g,uid=10001,gid=10001,mode=0755 \
    -v legumista-dev-cache:/var/cache/legumista \
    --cap-drop ALL --security-opt no-new-privileges:true \
    -p 127.0.0.1:8765:8000 legumista:dev -t http --host 0.0.0.0

./bench.py run experiments/easy-v1.toml --model models/<model>.toml \
    --mcp-url legumista=http://127.0.0.1:8765/mcp -q E-1 E-2 -c with-mcp -n 3
python3 analysis/grade_hard.py results/dev/easy-v1/<label>
```

- `--mcp-url NAME=URL` replaces one `[mcp.servers]` entry for the run and is recorded in
  `run.json`, so a run cannot be resumed against a different server by mistake.
- A server on this machine is reached from the VMs as `host.microsandbox.internal`, with
  only its port opened. `check` fails if it is not answering.
- `-q`/`--questions` runs a subset of the questions; `-c` and `-n` as usual.
- Rebuild the image and restart the container after each change
  (`docker rm -f legumista-dev`, then `docker build` and `docker run` again).
