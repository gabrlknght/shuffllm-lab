#!/usr/bin/env bash
# The whole loop for one prompt version:
#   lab/run.sh <ShuffLLM checkout> <label> [lab.py run options...]
#   lab/run.sh ../shuffllm my-test --models qwen3.5:4b --runs 2 --base http://127.0.0.1:11434/v1
# Builds the app from the checkout, starts a throwaway copy (own port and
# data folder, no window, no import), renders every scenario's prompt into
# prompts/<label>, stops the app, then runs the queue into results/
# (LAB_OUT=<dir> to write somewhere else). Rerunning skips finished runs.
# LAB_AB='{"...":false}' sets the page's PROMPT_AB switches, if it has any.
set -euo pipefail
app_dir=$(cd "${1:?usage: lab/run.sh <ShuffLLM checkout> <label> [lab.py run options]}" && pwd)
label=${2:?usage: lab/run.sh <ShuffLLM checkout> <label> [lab.py run options]}; shift 2
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/.." && pwd)
port=${LAB_PORT:-9899}
tmp=$(mktemp -d)
trap 'kill $app 2>/dev/null || true; rm -rf "$tmp"' EXIT

(cd "$app_dir" && go build -o "$tmp/shuffllm" .)
DB_DIR="$tmp/data" PORT=$port NO_BROWSER=1 APP_WINDOW=0 OLLAMA_URL=off "$tmp/shuffllm" >"$tmp/app.log" 2>&1 &
app=$!
for i in $(seq 1 50); do curl -sf "http://127.0.0.1:$port/api/version" >/dev/null && break; sleep 0.2; done
node "$here/gen-prompts.mjs" "http://127.0.0.1:$port" "$here/scenarios.json" "$root/prompts/$label"
kill $app; wait $app 2>/dev/null || true
out=${LAB_OUT:-$root/results}
python3 -I "$here/lab.py" run --prompts "$root/prompts/$label" --label "$label" --out "$out" "$@"
python3 -I "$here/lab.py" report --out "$out" --labels "$label"
