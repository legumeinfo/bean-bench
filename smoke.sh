#!/bin/sh
# A smoke test of one model: one replicate of every question in both conditions
# (16 runs for hard-v1), then provider verification and grading.
#
#   ./smoke.sh models/or-deepseek-v4.1-flash-1017-fp8.toml [experiments/hard-v1.toml]
#
# Results go to results/smoke/<experiment>/<model file name>; the full run goes to
# results/<experiment>/<model label>, so a smoke test never mixes into it.
set -eu
cd "$(dirname "$0")"
model=${1:?usage: ./smoke.sh MODEL.toml [EXPERIMENT.toml]}
exp=${2:-experiments/hard-v1.toml}
out="results/smoke/$(basename "$exp" .toml)/$(basename "$model" .toml)"

./bench.py check "$exp" --model "$model"
./bench.py run "$exp" --model "$model" -n 1 -o "$out"
if grep -q '^backend *= *"openrouter"' "$model"; then
    ./bench.py upstream "$out"
fi
python3 analysis/grade_hard.py "$out" -o "$out/graded.csv"
echo "smoke test done: $out"
