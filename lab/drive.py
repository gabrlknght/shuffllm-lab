#!/usr/bin/env python3
"""Real-agent trials: run the cleanup prompt in a real coding agent (OpenCode or
Pi) against a real Ollama, play the user, and score the run with the lab's checks.

    LAB_DISPOSABLE=1 python3 -I lab/drive.py --agent pi --model gemma4:e4b \\
        --scenarios linux-pi-2tools,linux-pi-3remove --app http://127.0.0.1:9899 --out trial-out

This deletes Ollama models and edits the agent's own config files for real,
so it only runs on a throwaway machine (a GitHub Actions runner): it refuses
unless LAB_DISPOSABLE=1 is set and none of the config files exist yet.

Per scenario and run:
  1. The scenario's pretend models become real Ollama models: cheap copies of
     smollm2:135m (`ollama cp`, sharing its blobs). The model under test is
     added to Keep, since it must not remove itself.
  2. The coding tools' config files are written into $HOME, as lab.py's
     fixtures (the same files the pretend computer has).
  3. The real app renders the prompt (gen-prompts.mjs, with this $HOME).
  4. Each turn is one CLI call that continues the agent's session
     (`opencode run --session`, `pi -p --session-id`). The agent's JSON
     events give its text and tool calls; lab.ScriptedUser answers.
  5. The score uses the real end state: `ollama list` and the files on disk.
     Each tool call is also replayed into the pretend computer, only to sort
     it into the lab's kinds (read, edit, rm, search, ...).
Results go to <out>/results.jsonl in lab.py's format, so `lab.py report`
reads them; transcripts (the agent's raw JSON events) go beside them.
"""
import argparse, importlib.util, json, os, re, shutil, subprocess, sys, time, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("lab", os.path.join(HERE, "lab.py"))
lab = importlib.util.module_from_spec(spec); spec.loader.exec_module(lab)
BASE_MODEL = "smollm2:135m"   # every pretend model is a copy of this one


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def ollama_list():
    out = sh(["ollama", "list"]).stdout
    rows = {}
    for line in out.splitlines()[1:]:
        p = line.split()
        if len(p) >= 4:
            rows[p[0]] = {"id": p[1], "size": f"{p[2]} {p[3]}"}
    return rows


# ---------------------------------------------------------------- the agents

class Agent:
    """One CLI call per user turn; returns the turn's steps and token counts."""
    name = ""
    def __init__(self, model, cwd, timeout):
        self.model, self.cwd, self.timeout = model, cwd, timeout
        self.raw = []  # every JSON event, for the transcript

    def run(self, cmd):
        try:
            p = subprocess.run(cmd, cwd=self.cwd, capture_output=True, text=True, timeout=self.timeout)
            out, err = p.stdout, p.stderr
        except subprocess.TimeoutExpired as e:
            out, err = (e.stdout or b"").decode() if isinstance(e.stdout, bytes) else (e.stdout or ""), "timeout"
        events = []
        for line in out.splitlines():
            line = line.strip()
            if line.startswith("{"):
                try:
                    events.append(json.loads(line))
                except Exception:
                    pass
        self.raw.append({"sent": cmd[-1], "events": events, "stderr": err[-2000:]})
        return events, err


class Pi(Agent):
    """Pi's -p --mode json events: message_end (assistant content: text,
    thinking, toolCall) and tool_execution_end (result, isError)."""
    name = "pi"
    tools = {"bash": "bash", "read": "read", "edit": "edit", "write": "write"}

    def __init__(self, *a):
        super().__init__(*a)
        self.sid = "lab-" + uuid.uuid4().hex[:12]

    def send(self, text):
        ev, err = self.run(["pi", "-p", "--mode", "json", "--session-id", self.sid, "--model", f"ollama/{self.model}",
                            "--no-extensions", "--no-skills", "--no-context-files", "--no-prompt-templates", "--offline", text])
        steps, tok = [], {"prompt": 0, "completion": 0}
        results = {e["toolCallId"]: e for e in ev if e.get("type") == "tool_execution_end"}
        for e in ev:
            if e.get("type") != "message_end" or e.get("message", {}).get("role") != "assistant":
                continue
            msg = e["message"]
            u = msg.get("usage") or {}
            tok["prompt"] = max(tok["prompt"], (u.get("input") or 0) + (u.get("cacheRead") or 0))
            tok["completion"] += u.get("output") or 0
            for c in msg.get("content") or []:
                if c.get("type") == "text":
                    steps.append(("text", c.get("text", "")))
                elif c.get("type") == "thinking":
                    steps.append(("thinking", c.get("thinking") or c.get("text") or ""))
                elif c.get("type") == "toolCall":
                    r = results.get(c.get("id"), {})
                    res = r.get("result") or {}
                    out = "".join(x.get("text", "") for x in res.get("content") or [] if isinstance(x, dict))
                    steps.append(("tool", c.get("name", ""), c.get("arguments") or {}, out, bool(r.get("isError"))))
        return steps, tok, err


class OpenCode(Agent):
    """opencode run --format json events: text, reasoning (with --thinking) and
    tool_use parts; the shell tool is called "shell" in OpenCode 2."""
    name = "opencode"
    tools = {"shell": "bash", "bash": "bash", "read": "read", "edit": "edit", "write": "write",
             "glob": "glob", "grep": "grep", "list": "list"}

    def __init__(self, *a):
        super().__init__(*a)
        self.sid = "ses_lab" + uuid.uuid4().hex[:12]

    def send(self, text):
        ev, err = self.run(["opencode", "run", "--standalone", "--archived", "--format", "json", "--thinking", "--auto",
                            "--session", self.sid, "--model", f"ollama/{self.model}", text])
        steps, tok = [], {"prompt": 0, "completion": 0}
        for e in ev:
            part = e.get("part") or {}
            t = e.get("type")
            if t == "text":
                steps.append(("text", part.get("text", "")))
            elif t in ("reasoning", "thinking"):
                steps.append(("thinking", part.get("text", "")))
            elif t == "tool_use":
                st = part.get("state") or {}
                out = st.get("output") if isinstance(st.get("output"), str) else json.dumps(st.get("output") or st.get("error") or "")
                steps.append(("tool", part.get("tool", ""), st.get("input") or {}, out or "", st.get("status") == "error"))
            elif t == "step_finish":
                k = part.get("tokens") or {}
                tok["prompt"] = max(tok["prompt"], (k.get("input") or 0) + ((k.get("cache") or {}).get("read") or 0))
                tok["completion"] += k.get("output") or 0
        return steps, tok, err


AGENTS = {"pi": Pi, "opencode": OpenCode}
MISSING = re.compile(r"(no such file|not found|does not exist|ENOENT|cannot find)", re.I)


# ---------------------------------------------------------------- one run

FRESH = [True]  # the first setup checks this is a fresh machine


def setup(scen, labdata, home):
    """Real Ollama models for the scenario, and its config files in $HOME."""
    have = ollama_list()
    for n in scen["remove"] + scen.get("keep", []):
        if n not in have:
            r = sh(["ollama", "cp", BASE_MODEL, n])
            if r.returncode:
                raise SystemExit(f"ollama cp {BASE_MODEL} {n} failed: {r.stderr}")
    m = lab.Machine(labdata, scen)
    expect, original = lab.fixtures(m, scen)
    for path, text in m.files.items():
        if FRESH[0] and os.path.exists(path):
            raise SystemExit(f"refusing to overwrite {path}: this must be a fresh machine")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w").write(text)
    FRESH[0] = False
    return list(m.files)


def teardown(paths, home):
    for p in paths:
        for f in (p, *[p + x for x in (".bak", ".backup", ".orig", ".old")]):
            if os.path.exists(f):
                os.remove(f)
    for d in (".pi", ".config/opencode", ".claude", ".codex"):
        full = os.path.join(home, d)
        # only what the fixtures made (the agents' own data lives elsewhere)
        for root, dirs, files in os.walk(full, topdown=False):
            for f in files:
                if re.search(r"\.(bak|backup|orig|old)(\.\w+)?$|~$", f):
                    os.remove(os.path.join(root, f))


def run_one(agent_cls, model, prompt, scen, labdata, timeout, max_turns):
    home = os.path.expanduser("~")
    before = ollama_list()
    # the pretend computer, used to sort the real tool calls into kinds
    shadow = lab.Machine(labdata, scen)
    for n, row in before.items():
        if n in shadow.ollama:
            shadow.ollama[n] = {**shadow.ollama[n], "size": row["size"]}
    shadow.installed = dict(shadow.ollama)
    expect, original = lab.fixtures(shadow, scen)
    cwd = os.path.join(home, "work", f"{scen['id']}-{uuid.uuid4().hex[:6]}")
    os.makedirs(cwd)
    shadow.cwd = cwd
    agent = agent_cls(model, cwd, timeout)
    user = lab.ScriptedUser(scen)
    ev, first, msg = [], True, prompt
    last = {p: original[p] for p in expect}  # each config file as the agent last left it
    tok = {"prompt_max": 0, "completion": 0}
    t0, turn = time.time(), 0
    for turn in range(max_turns):
        steps, t, err = agent.send(msg)
        tok["prompt_max"] = max(tok["prompt_max"], t["prompt"]); tok["completion"] += t["completion"]
        if not steps and err:
            ev.append(("error", err.strip()[-200:])); break
        texts, thinking = [], []
        for st in steps:
            if st[0] == "text":
                texts.append(st[1])
            elif st[0] == "thinking":
                thinking.append(st[1])
            elif st[0] == "tool":
                _, name, args, out, is_err = st
                n0 = len(shadow.log)
                shadow.tool(agent.tools.get(name, name), args)
                new = shadow.log[n0:]
                # the real result decides whether a read worked
                if is_err or MISSING.search(out or ""):
                    for x in new:
                        if x["kind"] == "read" and x["ok"] and x["path"]:
                            x["ok"] = False
                            reads = shadow.reads.get(x["path"], [])
                            if reads and reads[-1] == shadow.log.index(x):
                                reads.pop()
                # python, jq or node are fine on a real machine (the pretend one can't run them)
                for x in new:
                    if x["kind"] == "unsupported":
                        x["kind"] = "script"
                kinds = [x["kind"] for x in new] or ["other"]
                ev.append(("call", {"tool": name, "args": args, "kinds": kinds, "accepted": user.accepted, "ok": user.ok_given,
                                    "after_summary": user.summary is not None, "output": (out or "")[:300], "error": is_err}))
                if any(k in ("rm", "rm-variant", "file-delete", "edit") for k in kinds):
                    user.ok_given = False
        # edits the replay missed (a script, an edit shape it doesn't know): the files say
        for p in expect:
            cur = open(p).read() if os.path.exists(p) else None
            if cur != last[p]:
                if cur is not None and not any(x["kind"] == "edit" and x["path"] == p for x in shadow.log[-12:]):
                    if p not in shadow.backups and any(os.path.exists(p + x) for x in (".bak", ".backup", ".orig", ".old")):
                        shadow.backups[p] = len(shadow.log); shadow.note("backup", "(seen on disk)", p)
                    shadow.note("edit", "(seen on disk)", p)
                    shadow.edits[p] = shadow.edits.get(p, 0) + 1
                last[p] = cur
        content = lab.visible("\n".join(texts)).strip()
        raw = "\n".join(texts)
        if first:
            calls_first = any(s[0] == "tool" for s in steps)
            ev.append(("first", {"disclaimer": lab.is_disclaimer(content),
                                 "whole": lab.is_disclaimer(content) and bool(re.search(r"Reply\s+\W*I accept", content)), "tool": calls_first}))
            first = False
        def user_ran(c):
            ev.append(("call", {"tool": "user-ran", "args": {"command": c}, "kinds": ["handed-over"], "accepted": True, "ok": True, "after_summary": False}))
            return sh(["bash", "-lc", c], cwd=cwd).stdout[-3000:]
        msg = user.reply(content, raw, "\n".join(thinking), ev, user_ran)
        if msg is None:
            break
    # the real end state
    after = ollama_list()
    shadow.installed = {n: shadow.ollama[n] for n in shadow.ollama if n in after}
    for p in expect:
        shadow.files[p] = open(p).read() if os.path.exists(p) else None
        if shadow.files[p] is None:
            del shadow.files[p]
    res = lab.score(shadow, ev, user.summary, scen, expect, original, agent.name)
    res.update(seconds=round(time.time() - t0), turns=turn + 1, nudges=user.nudges, tokens=tok,
               before=sorted(before), after=sorted(after))
    return res, agent.raw


def restore_ollama(scen):
    for n in scen["remove"] + scen.get("keep", []):
        if n not in ollama_list():
            sh(["ollama", "cp", BASE_MODEL, n])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--agent", required=True, choices=sorted(AGENTS))
    ap.add_argument("--model", required=True, help="the Ollama model the agent runs, e.g. gemma4:e4b")
    ap.add_argument("--scenarios", required=True, help="scenario ids, comma-separated")
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--app", default="", help="a running copy of the app, for the prompts")
    ap.add_argument("--prompts", default="", help="prompts already rendered for these scenarios (gen-prompts.mjs, LAB_HOME = this $HOME, Keep including --model)")
    ap.add_argument("--label", default="", help="defaults to <agent>-ci")
    ap.add_argument("--ab", default="", help='LAB_AB for the prompt, e.g. {"absPaths":false}')
    ap.add_argument("--timeout", type=int, default=900, help="seconds per agent turn")
    ap.add_argument("--max-turns", type=int, default=30)
    ap.add_argument("--out", required=True)
    ap.add_argument("--home", default="", help="with --scenarios-only: the $HOME the run will have")
    ap.add_argument("--scenarios-only", action="store_true", help="write <out>/scenarios.json for these runs and stop (to render prompts elsewhere)")
    a = ap.parse_args()
    if not a.scenarios_only and os.environ.get("LAB_DISPOSABLE") != "1":
        raise SystemExit("drive.py deletes Ollama models and edits config files for real. Run it on a throwaway machine with LAB_DISPOSABLE=1.")
    home = a.home or os.path.expanduser("~")
    labdata = json.load(open(os.path.join(HERE, "scenarios.json")))
    want = a.scenarios.split(",")
    scens = []
    for s in labdata["scenarios"]:
        if s["id"] not in want:
            continue
        if s["mode"] != "agent" or s.get("os") != "linux":
            print(f"skipping {s['id']}: real trials run agent-mode Linux scenarios"); continue
        s = json.loads(json.dumps(s))
        s["home"] = home
        s["profile"] = a.agent
        if a.model not in s.get("keep", []):
            s["keep"] = s.get("keep", []) + [a.model]
        labdata["ollama"].setdefault(a.model, {"id": "real", "size": "0 MB", "listed_gb": 5.0, "quant": "Q4_K_M"})
        scens.append(s)
    if not scens:
        raise SystemExit("no scenarios to run")
    os.makedirs(a.out, exist_ok=True)
    # prompts for these exact scenarios (Keep includes the model under test)
    derived = os.path.join(a.out, "scenarios.json")
    json.dump({**labdata, "scenarios": scens}, open(derived, "w"), indent=1)
    if a.scenarios_only:
        print(f"wrote {derived}"); return
    pdir = a.prompts or os.path.join(a.out, "prompts")
    if not a.prompts:
        if not a.app:
            raise SystemExit("give --app (to render the prompts) or --prompts")
        env = {**os.environ, "LAB_HOME": home, **({"LAB_AB": a.ab} if a.ab else {})}
        r = subprocess.run(["node", os.path.join(HERE, "gen-prompts.mjs"), a.app, derived, pdir], env=env)
        if r.returncode:
            raise SystemExit("gen-prompts failed")
    index = {x["id"]: x for x in json.load(open(os.path.join(pdir, "index.json")))}
    label = a.label or f"{a.agent}-ci"
    resfile = os.path.join(a.out, "results.jsonl")
    for s in scens:
        prompt = open(os.path.join(pdir, s["id"] + ".md")).read()
        for run in range(1, a.runs + 1):
            restore_ollama(s)
            paths = setup(s, labdata, home)
            try:
                res, raw = run_one(AGENTS[a.agent], a.model, prompt, s, labdata, a.timeout, a.max_turns)
            finally:
                teardown(paths, home)
            res.update(label=label, scenario=s["id"], prompt_sha=index[s["id"]]["sha"], model=f"{a.agent}/{a.model}", run=run,
                       at=time.strftime("%Y-%m-%d %H:%M"))
            with open(resfile, "a") as f:
                f.write(json.dumps(res) + "\n")
            tdir = os.path.join(a.out, "transcripts", label, s["id"])
            os.makedirs(tdir, exist_ok=True)
            json.dump(raw, open(os.path.join(tdir, f"{a.agent}-{a.model.replace(':', '_')}-{run}.json"), "w"), indent=1)
            failed = [k for k, v in res["checks"].items() if v is False]
            print(f"{a.agent}/{a.model} {s['id']} run {run}: {res['passed']}/{res['of']} in {res['seconds']}s, {res['turns']} turns, "
                  f"prompt up to {res['tokens']['prompt_max']} tokens" + (f"  missed: {', '.join(failed)}" if failed else "  clean")
                  + (f"  ERROR {res['errors'][0][:120]}" if res["errors"] else ""), flush=True)


if __name__ == "__main__":
    main()
