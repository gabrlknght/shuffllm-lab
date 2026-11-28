#!/bin/bash
# Runs inside the throwaway container (see run.sh): installs the agent the
# way CI does, starts the fake ollama and the proxy, then drive.py.
set -e
AGENT=$1; SCEN=$2
mkdir -p /kit/bin && cp /repo/lab/dryrun/fake-ollama /kit/bin/ollama && chmod +x /kit/bin/ollama
export PATH=/kit/bin:/root/.opencode/bin:$PATH
if [ "$AGENT" = pi ]; then npm install -g --ignore-scripts "@earendil-works/pi-coding-agent@${PI_VERSION:-1.6.1}" >/dev/null 2>&1; pi --version; fi
if [ "$AGENT" = opencode ]; then curl -fsSL https://opencode.ai/v2/install | bash -s -- --version "${OC_VERSION:-2.2.7}" --no-modify-path >/dev/null; opencode --version; fi
export FAKE_OLLAMA_STATE=/root/.fake-ollama.json
echo "{\"smollm2:135m\": [\"9077fe9d2ae1\", \"270 MB\"], \"$TEST_MODEL\": [\"dc35e8d9c606\", \"6.6 GB\"]}" > $FAKE_OLLAMA_STATE
python3 /repo/lab/dryrun/proxy.py & sleep 1
LAB_DISPOSABLE=1 python3 -I /repo/lab/drive.py --agent $AGENT --model "$TEST_MODEL" --scenarios $SCEN \
  --prompts /kit/prompts --out /kit/out-$AGENT --label "$AGENT-dry" --timeout 900
