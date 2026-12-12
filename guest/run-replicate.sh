#!/bin/sh
# Runs as PID 1 inside each replicate's microVM and exits when pi finishes,
# which stops the VM. bench.py copies this directory to /bench before boot.
#
#   /bench/models.json          pi provider config (the model server)
#   /bench/extensions/*.js      pi extensions (tool budget, markup bounce)
#   /bench/mcp.json             MCP server config; present ONLY in MCP conditions
#   /bench/api_key              hosted-API credential, if the backend needs one;
#                               loaded into BENCH_API_KEY and deleted at once
#   /payload/pi-release/        pinned pi install (named volume, read here only)
#   /out/                       host directory: rep.jsonl, rep.stderr, DONE
#
# Everything else arrives as environment variables set by bench.py:
#   PI_MODEL, PI_THINKING, PI_PROMPT, PI_SYSTEM_PROMPT, PI_TOOLS, PI_TOOL_BUDGET,
#   PI_BOUNCE_MAX
set -eu

if [ -f /bench/api_key ]; then
    BENCH_API_KEY="$(cat /bench/api_key)"
    export BENCH_API_KEY
    rm -f /bench/api_key
fi

OUT=/out
AGENT_DIR=/scratch/pi-agent
PI_CLI=/payload/pi-release/node_modules/@earendil-works/pi-coding-agent/dist/bundle/cli.js

export PI_CODING_AGENT_DIR="$AGENT_DIR"
export PI_TELEMETRY=0
mkdir -p "$AGENT_DIR/extensions"
cp /bench/models.json "$AGENT_DIR/models.json"
cp /bench/extensions/*.js "$AGENT_DIR/extensions/"

MCP_FLAG="--no-mcp"
if [ -f /bench/mcp.json ]; then
    cp /bench/mcp.json "$AGENT_DIR/mcp.json"
    MCP_FLAG=""
fi

THINKING_FLAG=""
if [ -n "${PI_THINKING:-}" ]; then
    THINKING_FLAG="--thinking $PI_THINKING"
fi

# PI_TOOLS is a --tools allowlist; "none" (or unset) declares no tools at all.
TOOLS_FLAG="--no-tools"
if [ -n "${PI_TOOLS:-}" ] && [ "$PI_TOOLS" != "none" ]; then
    TOOLS_FLAG="--tools $PI_TOOLS"
fi

cd /scratch
RC=0
node "$PI_CLI" \
    -p --mode json --no-session --no-context-files \
    --model "$PI_MODEL" \
    --system-prompt "$PI_SYSTEM_PROMPT" \
    $THINKING_FLAG $TOOLS_FLAG $MCP_FLAG \
    "$PI_PROMPT" \
    >"$OUT/rep.jsonl" 2>"$OUT/rep.stderr" || RC=$?

echo "$RC" >"$OUT/DONE"
sleep 1   # let the host mount flush before PID 1 exits
exit "$RC"
