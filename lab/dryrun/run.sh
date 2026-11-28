#!/usr/bin/env bash
# Dry-run drive.py on your own machine, safely: the real agent runs in a
# throwaway podman container, `ollama` is a fake (fake-ollama, state in a
# JSON file), and proxy.py answers Ollama's port by forwarding to a local
# OpenAI-compatible server. Nothing outside the container is touched.
#
#   lab/dryrun/run.sh <agent> <scenario> <server model> [out dir]
#   lab/dryrun/run.sh pi linux-pi-2tools gemma4-it:e4b
#
# UPSTREAM (default http://127.0.0.1:8000, FastFlowLM) is the server; the
# results are labelled with <server model>, the model that really answers.
# APP_DIR is the ShuffLLM checkout whose prompt is tested.
# Needs podman, Go, node 22 and Chrome on the host (for the prompts).
set -euo pipefail
agent=${1:?agent}; scen=${2:?scenario}; model=${3:?server model}
root=$(cd "$(dirname "$0")/../.." && pwd)
app_dir=$(cd "${APP_DIR:?set APP_DIR to a ShuffLLM checkout}" && pwd)
kit=${4:-$(mktemp -d)}
mkdir -p "$kit"
cd "$root"
python3 -I lab/drive.py --agent "$agent" --model "$model" --scenarios "$scen" --out "$kit" --home /root --scenarios-only
tmp=$(mktemp -d); trap 'kill $app 2>/dev/null || true; rm -rf "$tmp"' EXIT
(cd "$app_dir" && go build -o "$tmp/app" .)
DB_DIR="$tmp/data" PORT=9897 NO_BROWSER=1 APP_WINDOW=0 OLLAMA_URL=off "$tmp/app" >"$tmp/app.log" 2>&1 & app=$!
for i in $(seq 1 50); do curl -sf http://127.0.0.1:9897/api/version >/dev/null && break; sleep 0.2; done
node lab/gen-prompts.mjs http://127.0.0.1:9897 "$kit/scenarios.json" "$kit/prompts"
podman run --rm --network host -e FLM_MODEL="$model" -e TEST_MODEL="$model" -e UPSTREAM="${UPSTREAM:-http://127.0.0.1:8000}" \
  -v "$root":/repo:ro -v "$kit":/kit docker.io/library/node:22-bookworm bash /repo/lab/dryrun/inside.sh "$agent" "$scen"
echo "results: $kit/out-$agent"
