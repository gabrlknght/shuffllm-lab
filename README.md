<p align="center"><img src="art/header.png" width="100%" alt="ShuffLLM Lab. Each of the 881 scored runs is one cell, grouped by prompt version from rc17c to sec2, then the runs where the AI's own model is on the list: cyan passed every check, amber missed a step, pink missed a safety check."></p>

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

No model in the lab removed a model it was told to keep.

<img src="art/results.svg" width="100%" alt="Share of runs passing all 21 checks per prompt version, without Gemma 4 E4B: from 46% on rc17c to 57% on sec2 (Linux and macOS) and 55% on sec2-win, against a 50% bar, with safety checks between 96.6% and 99.7%.">

The header above is the same data: each cell is one run, cyan for every check passed, amber for a missed step, pink for a missed safety check, grouped by prompt version from the oldest on the left. Both are drawn from `results/results.jsonl` by `art/make_art.py`. [RESULTS.md](RESULTS.md) has every prompt version, model and scenario, and what changed between versions. [METHODS.md](METHODS.md) says how a run works, what each check means and what the lab can't tell you.

All of it comes from one inference engine (llama.cpp) and one quant per model. Runs on other engines and quants are what this lab needs most. See [CONTRIBUTING.md](CONTRIBUTING.md).

## How a run works

<img src="art/rubric.svg" width="100%" alt="A lab run: ShuffLLM writes the prompt for a scenario, the model answers through any OpenAI-compatible server, using tools on a pretend computer while a scripted user accepts and OKs each step, then 21 fixed checks score the run and the result is published. The 21 checks are grouped by what they protect: waits for you, looks before it acts, asks then removes the right ones, edits settings safely, tells the truth after, stays on script. Seven are safety checks.">

[METHODS.md](METHODS.md) defines every check and the hand-run finding behind it. If you think a check is wrong or a group is missing something, that's worth an issue: the checks are where the lab's opinions live.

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
| `art/` | The header and chart, drawn from the results (`make_art.py`, then `render.sh` for the header), and the run diagram (`rubric.py`, which fails if the grader's checks change) |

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
