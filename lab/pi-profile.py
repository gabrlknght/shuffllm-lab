#!/usr/bin/env python3
"""Make lab/profiles/pi-extended.json from a Pi session export (Pi's /export,
an .html file): the system prompt and every tool that Pi setup offered the
model, with its home and working folders replaced by {home} and {cwd}.

    python3 -I lab/pi-profile.py <pi-session.html> [home folder]

Scenarios with "profile": "pi-ext" use it, so a run sees what a real Pi with
extensions shows a model (the 11-29 laptop: 23 tools, ~8k tokens before the
prompt). The file holds other projects' prompt text (Pi's extensions), so it
stays out of git: make your own from your own Pi.
Standard library only.
"""
import base64, json, os, re, sys

src = sys.argv[1]
html = open(src, encoding="utf-8").read()
m = re.search(r'<script id="session-data" type="application/json">(.*?)</script>', html, re.S)
if not m:
    sys.exit("no session-data block: is this a Pi /export file?")
raw = m.group(1).strip()
try:
    d = json.loads(raw)
except ValueError:  # Pi 1.7 stores it base64-encoded
    d = json.loads(base64.b64decode(raw))
cwd = d["header"].get("cwd", "")
home = sys.argv[2] if len(sys.argv) > 2 else (cwd if cwd.count("/") == 2 else os.path.dirname(cwd))


def sub(t):
    if cwd:
        t = t.replace(cwd, "{cwd}")
    if home:
        t = t.replace(home, "{home}")
    return t


out = {"about": f"Made by lab/pi-profile.py from a Pi export ({os.path.basename(src)}). {{cwd}} and {{home}} are filled in per run.",
       "systemPrompt": sub(d["systemPrompt"]),
       "tools": [{"name": t["name"], "description": sub(t.get("description", "")), "parameters": json.loads(sub(json.dumps(t.get("parameters", {}))))} for t in d["tools"]]}
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(here, "profiles"), exist_ok=True)
dst = os.path.join(here, "profiles", "pi-extended.json")
json.dump(out, open(dst, "w"), indent=1)
print(f"{dst}: {len(out['systemPrompt'])} characters of system prompt, {len(out['tools'])} tools")
