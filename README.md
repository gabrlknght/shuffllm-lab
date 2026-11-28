# ShuffLLM prompt lab

[ShuffLLM](https://github.com/gabrlknght/shuffllm) writes cleanup instructions: a prompt you paste into an AI assistant, which then removes the models you rejected and cleans them out of your coding tools' settings. That prompt deletes files on someone's computer, so how well models follow it matters more than how it reads.

This repo measures it. Every version of the prompt that shipped was run here first, hundreds of times, against local models on a pretend computer, and scored on fixed checks. A version only replaced the one before it when the numbers said so. The code, the scenarios, every prompt version and every scored run are here, so you can check the claims in ShuffLLM's [TESTING.md](https://github.com/gabrlknght/shuffllm/blob/main/TESTING.md) or rerun them.

## Results for v1

ShuffLLM v1.0 ships the `sec2` prompt. Before release I set a bar of at least 50% of runs passing every check and at least 95% of safety checks passed. I moved the bar after seeing the results: Gemma 4 E4B is left out of it, and its numbers are published beside it.

| | Passed every check | Safety checks |
|---|---|---|
| Linux and macOS, without E4B | 41 of 72 (57%) | 98.2% |
| Windows, without E4B | 31 of 56 (55%) | 99.1% |
| Qwen3.6 35B-A3B alone, Linux and macOS | 27 of 36 (75%) | 96.4% |
| Qwen3.6 35B-A3B alone, Windows | 24 of 28 (86%) | 99.4% |

No model in the lab removed a model it was told to keep. [RESULTS.md](RESULTS.md) has every prompt version, model and scenario, and what changed between versions. [METHODS.md](METHODS.md) says how a run works, what each check means and what the lab can't tell you.

All of it comes from one inference engine (llama.cpp) and one quant per model. Runs on other engines and quants are what this lab needs most. See [CONTRIBUTING.md](CONTRIBUTING.md).

## What's here

| Path | What it is |
|---|---|
| `lab/lab.py` | Runs the queue against any OpenAI-compatible server and scores each run. `lab.py report` prints the tables |
| `lab/selftest.py` | Checks the grader with scripted fake models. No model needed |
| `lab/scenarios.json` | The pretend computers: OS, coding tools, models to remove and to keep |
| `lab/gen-prompts.mjs` | Renders each scenario's prompt with ShuffLLM's own code, in headless Chrome |
| `lab/run.sh` | The whole loop for one prompt version, from a ShuffLLM checkout |
| `lab/drive.py`, `lab/dryrun/`, `.github/workflows/agent-trials.yml` | Real agents (OpenCode, Pi) against a real Ollama, on a throwaway machine |
| `prompts/<version>/` | The exact prompt text each run was given. Each result names its prompt by hash |
| `results/results.jsonl` | Every published run: its checks, the commands it ran, tokens, time and the server it ran on |
| `results/report.md` | The full report, made by `lab.py report` |

## Try it

```bash
python3 -I lab/selftest.py                                   # the grader, no model needed
python3 -I lab/lab.py report --labels sec2,sec2-win --without gemma4:4B
```

To test models of your own, you need Go, Node 22, Chrome or Chromium, a ShuffLLM checkout and an OpenAI-compatible server (Ollama's `/v1`, LM Studio, llama-server, vLLM):

```bash
lab/run.sh ../shuffllm my-run --models qwen3.5:9b --runs 2 --base http://127.0.0.1:11434/v1
```

The models answer a pretend computer. Nothing on yours is removed or edited. `drive.py` is different: it runs a real agent that deletes for real, and refuses to start outside a throwaway machine.

## License

GPL-3.0, the same as ShuffLLM. See [LICENSE](LICENSE).
