#!/usr/bin/env python3
"""Copy finished runs into this repo's results/results.jsonl.

    python3 -I lab/import-results.py <results.jsonl> <label>[,<label>...]

Rows with those labels replace the ones already here, so importing a label
again after more runs finish is safe. Every row's prompt must be one of the
saved prompts under prompts/ (matched by its hash), so each published
result can be traced to the exact text the model was given.
"""
import glob, json, os, sys

here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src, labels = sys.argv[1], set(sys.argv[2].split(","))
known = {}
for idx in glob.glob(os.path.join(here, "prompts", "*", "index.json")):
    for x in json.load(open(idx)):
        known.setdefault(x["sha"], os.path.basename(os.path.dirname(idx)))
new = [json.loads(l) for l in open(src) if l.strip()]
new = [r for r in new if r.get("label") in labels]
missing = sorted({(r["label"], r.get("prompt_sha")) for r in new if r.get("prompt_sha") not in known})
if missing:
    sys.exit(f"no saved prompt for: {missing}")
dst = os.path.join(here, "results", "results.jsonl")
old = [json.loads(l) for l in open(dst) if l.strip()] if os.path.exists(dst) else []
rows = [r for r in old if r.get("label") not in labels] + new
with open(dst, "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
for lb in sorted(labels):
    n = [r for r in new if r["label"] == lb]
    print(f"{lb}: {len(n)} runs, prompts {sorted({known[r['prompt_sha']] for r in n})}")
