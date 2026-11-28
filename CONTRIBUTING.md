# Contributing

The most useful thing you can send is runs from a setup this lab hasn't covered. Every published result so far comes from llama.cpp with one quant per model. Ollama, LM Studio, vLLM and MLX each apply their own chat template, parse tool calls their own way and pick their own default context. Each of those can change how well the same model follows the prompt.

Also welcome:

- a check you think is wrong, a scenario you think is unfair, or a bar you think is badly chosen. Open an issue and say why.
- a real cleanup that went differently from what the lab predicts for that model and app. Real runs are how the lab's pretend computer gets corrected.
- new scenarios: other coding tools, other operating systems, other ways of installing models.

## Sending your runs

For now, runs come in as pull requests.

1. Add your server to `lab/backends.json`: its address, the engine and version, and the context it gives each model. The lab records this on every run.
2. Run the current prompt from a ShuffLLM checkout, with a label that names your setup:
   ```bash
   lab/run.sh ../shuffllm sec2-ollama-q4 --models qwen3.5:9b --runs 4 --base http://127.0.0.1:11434/v1
   ```
   Four runs of every scenario is the standard. Fewer makes a difference of one or two runs look like a finding.
3. Check the grader still passes: `python3 -I lab/selftest.py`.
4. Open a pull request with the new lines in `results/results.jsonl` and the new folder under `prompts/`. In the description, give the engine and version, the model files and quants, the hardware, and anything you changed from the defaults.

Please don't edit result lines by hand. If a run looks wrongly scored, say so in the pull request, and we'll fix the grader and rescore.

`results/transcripts/` stays on your computer (it's git-ignored). It holds the full conversation of each run, which you may want to read yourself. It only ever shows the pretend computer, but look before you share one.

## Where this is going

Plans, not promises:

- **A `lab.py submit` command** that bundles your results, your server details, the prompt's hash and the lab's commit into one file.
- **Rescoring in CI.** A run's score follows from its transcript, so CI can replay each submitted transcript against the pretend computer and check it scores what the result says. That catches mistakes and made-up results, and it's the reason transcripts would have to come with submissions.
- **Opt-in only.** ShuffLLM itself will never send anything here. Contributing stays something you choose to do, through a pull request you can read first.

## Code

Run `python3 -I lab/selftest.py` after any change to `lab/lab.py`. A change to a check needs a selftest case that fails without it. By contributing you agree to license your work under GPL-3.0, as the rest of this repo is.

Questions that aren't a bug or a proposal are welcome as issues too.
