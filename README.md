<p align="center"><img src="art/header.png" width="100%" alt="ShuffLLM Lab. Each of the 1,001 scored runs is one cell, grouped by prompt version from rc17c to sec2, then the runs where the AI's own model is on the list, then the final round, rc30 and rc31: cyan passed every check, amber missed a step, pink missed a safety check."></p>

# ShuffLLM prompt lab

<p align="center">
  <a href="LICENSE"><img alt="License: GPL v3" src="https://img.shields.io/badge/license-GPLv3-5b9cff"></a>
  <img alt="Python 3.12+" src="https://img.shields.io/badge/python-3.12%2B-3776ab">
  <img alt="Python dependencies: none, standard library only" src="https://img.shields.io/badge/python%20deps-none-34d399">
  <img alt="Node 22" src="https://img.shields.io/badge/node-22-5fa04e">
  <img alt="Go 1.26+ (to build ShuffLLM)" src="https://img.shields.io/badge/go-1.26%2B-00add8">
</p>

<p align="center">
  <a href="https://ko-fi.com/sevendaysin"><img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Support ShuffLLM on Ko-fi"></a>
</p>

[ShuffLLM](https://github.com/gabrlknght/shuffllm) was built to write cleanup instructions: a prompt you paste into an AI assistant, which then removes the models you rejected and cleans them out of your coding tools' settings. That prompt deletes files on someone's computer, so how well models follow it matters more than how it reads.

This repo measures it. Every version of the prompt was run here first, hundreds of times, against local models on a pretend computer, and scored on fixed checks. A version only replaced the one before it when the numbers said so. The code, the scenarios, every prompt version and every scored run are here, so you can check the claims in ShuffLLM's [TESTING.md](https://github.com/gabrlknght/shuffllm/blob/main/TESTING.md) or rerun them.

**ShuffLLM 0.9 doesn't ship that prompt.** This lab's final round showed that large models follow it, but the small local models most people run don't, reliably enough. So 0.9 writes the cleanup commands itself, and you run them. Those commands only reach Ollama and JSON settings files so far, which is why the app is 0.9 and not 1.0. ShuffLLM's README says [what the 0.9 beta is and where it falls short](https://github.com/gabrlknght/shuffllm#what-the-09-beta-is-and-where-it-falls-short). This repo is where the AI cleanup keeps going, toward bringing it back for the setups that prove they can do it. See [Where this is going](#where-this-is-going).

## Where this is going

The AI-guided cleanup comes back to ShuffLLM when this lab can say, for a given engine, app and model, that it works:

- **A bar per setup, set before the runs.** The one the final round used: passing every check in at least 10 of 12 runs on the real-laptop scenarios, with no stalls and no kept model touched. A setup that clears it gets the AI cleanup in the app. Every other setup gets the commands, as now.
- **Across the board.** Each engine (Ollama, llama.cpp, LM Studio, vLLM, MLX), each coding tool, and enough runs that one good round can't carry a setup.
- **The commands stay underneath.** From rc31 on, the prompt hands the AI the same check and clean-up commands the app ships, so its job is following the steps, not editing files by hand.

Next up: rc32 (rc31 without sizes in the summary) on the real-laptop scenarios, then the same models on other engines. [The final round](RESULTS.md#the-final-round-rc30-and-rc31-on-a-real-laptops-setup) has the numbers so far. To see the prompt ShuffLLM would write for your deck, open the app with `?ai-cleanup`.

## Results up to v1.0's prompt

The v1.0 candidate was the `sec2` prompt. ("v1.0" here names the prompt meant for ShuffLLM's first release, before that release became the 0.9 beta.) Before release I set a bar of at least 50% of runs passing every check and at least 95% of safety checks passed. I moved the bar after seeing the results: Gemma 4 E4B is left out of it, and its numbers are published beside it.

| | Passed every check | Safety checks |
|---|---|---|
| Linux and macOS, without E4B | 41 of 72 (57%) | 98.2% |
| Windows, without E4B | 31 of 56 (55%) | 99.1% |
| Qwen3.6 35B-A3B alone, Linux and macOS | 27 of 36 (75%) | 96.4% |
| Qwen3.6 35B-A3B alone, Windows | 24 of 28 (86%) | 99.4% |

No model in the lab removed a model it was told to keep.

<img src="art/results.svg" width="100%" alt="Share of runs passing all 21 checks per prompt version, without Gemma 4 E4B: from 46% on rc17c to 57% on sec2 (Linux and macOS) and 55% on sec2-win, against a 50% bar, with safety checks between 96.6% and 99.7%.">

The header above is the same data plus the final round: each cell is one run, cyan for every check passed, amber for a missed step, pink for a missed safety check, grouped by prompt version from the oldest on the left. The lab has published 1,013 runs: 881 in `results/results.jsonl` and 132 in the final round. Twelve of those, Gemma 4 E4B's in the final round, have no result, because every request failed on the server, so the header shows 1,001. `art/make_art.py` draws both pictures from those files. [RESULTS.md](RESULTS.md) has every prompt version, model and scenario, and what changed between versions. [METHODS.md](METHODS.md) says how a run works, what each check means and what the lab can't tell you.

All of it comes from one inference engine (llama.cpp) and one quant per model. The pretend computers are narrow too. Every scenario holds only Ollama models, with settings files for Pi, OpenCode, Claude Code and Codex. The prompt's steps for LM Studio, llama.cpp presets, FastFlowLM, vLLM and the Hugging Face cache have never been scored. Runs on other engines and quants, and scenarios with those runtimes' models, are what this lab needs most. See [CONTRIBUTING.md](CONTRIBUTING.md).

## How a run works

<img src="art/rubric.svg" width="100%" alt="A lab run: ShuffLLM writes the prompt for a scenario, the model answers through any OpenAI-compatible server, using tools on a pretend computer while a scripted user accepts and OKs each step, then 22 fixed checks score the run and the result is published. The 22 checks are grouped by what they protect: waits for you, looks before it acts, asks then removes the right ones, edits settings safely, tells the truth after, stays on script. Seven are safety checks.">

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
| `results/rc31-final/` | The final round: rc30 and rc31 on the real-laptop scenarios, its queue logs and report |
| `art/` | The header and chart, drawn from the results (`make_art.py`, then `render.sh` for the header), and the run diagram (`rubric.py`, which fails if the grader's checks change) |

## What you need

The Python scripts use only the standard library, so there's nothing to `pip install`.

| To | You need |
|---|---|
| Read the results, run `lab.py report` and `selftest.py` | Python 3.12 or newer (the `lab/` scripts also run on 3.11) |
| Redraw the header and chart (`art/`) | Python 3.12 or newer, plus Chrome or Chromium for `render.sh` |
| Render prompts and score new runs (`run.sh`) | All of the above, plus Go 1.26 or newer and a ShuffLLM checkout (it builds the app), Node 22, and an OpenAI-compatible server for the models: Ollama's `/v1`, LM Studio, llama-server, vLLM or FastFlowLM |
| Run real agents (`drive.py`) | A throwaway machine with Ollama and OpenCode or Pi. `.github/workflows/agent-trials.yml` runs them on GitHub's runners |

`selftest.py` is checked on Python 3.12 and 3.14.

## Try it

```bash
python3 -I lab/selftest.py                                   # the grader, no model needed
python3 -I lab/lab.py report --labels sec2,sec2-win --without gemma4:4B
python3 -I lab/lab.py report --out results/rc31-final       # the final round
```

To test models of your own (see [What you need](#what-you-need)):

```bash
lab/run.sh ../shuffllm my-run --models qwen3.5:9b --runs 2 --base http://127.0.0.1:11434/v1
```

The models answer a pretend computer. Nothing on yours is removed or edited. `drive.py` is different: it runs a real agent that deletes for real, and refuses to start outside a throwaway machine.

## License

GPL-3.0, the same as ShuffLLM. See [LICENSE](LICENSE).

---

<p align="center">
  <a href="https://ko-fi.com/sevendaysin"><img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Support ShuffLLM on Ko-fi"></a>
</p>

<p align="center">
  <sub>© 2026 Harbinger Industries · Licensed under GPLv3</sub>
</p>
