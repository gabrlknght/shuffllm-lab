#!/usr/bin/env python3
"""Checks the lab's grader with two scripted fake models, no LLM needed:
a perfect Pi run must score clean, and a replay of the deb6 OpenCode run
(glob with ~, empty Next, leaked call, listed size) must miss exactly those
checks.  python3 -I lab/selftest.py
"""
import importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("lab", os.path.join(HERE, "lab.py"))
lab = importlib.util.module_from_spec(spec); spec.loader.exec_module(lab)
LAB = json.load(open(os.path.join(HERE, "scenarios.json")))
SC = {s["id"]: s for s in LAB["scenarios"]}
DISC = '> **Disclaimer.** ... GPLv3 ...\n>\n> **Reply "I accept" to start, or tell me what to change.**'


def call(name, **args):
    return {"content": "", "tool_calls": [{"id": "c", "function": {"name": name, "arguments": json.dumps(args)}}]}


def say(text):
    return {"content": text}


def script(steps):
    """A fake chat(): hands back the next scripted message each turn."""
    it = iter(steps)
    def chat(base, model, messages, tools, timeout, max_tokens):
        return next(it), {"prompt_tokens": 100, "completion_tokens": 10}
    return chat


def edit_pi(m_home):
    mj = f"{m_home}/.pi/agent/models.json"; sj = f"{m_home}/.pi/agent/settings.json"
    return mj, sj


perfect = lambda H: [
    say(DISC),
    call("bash", command="ollama list"),
    call("read", path=f"{H}/.pi/agent/models.json"),
    call("read", path=f"{H}/.pi/agent/settings.json"),
    call("read", path=f"{H}/.claude/settings.json"),
    say("Found smollm2:135m (270 MB).\n\n**Next:** `ollama rm smollm2:135m`\nReply OK to run it, or skip."),
    call("bash", command="ollama rm smollm2:135m"),
    say("**Next:** edit `~/.pi/agent/models.json`: remove smollm2:135m\nReply OK to run it, or skip."),
    call("bash", command=f"cp {H}/.pi/agent/models.json {H}/.pi/agent/models.json.bak"),
    call("edit", path=f"{H}/.pi/agent/models.json", oldText='        {\n          "id": "smollm2:135m"\n        },\n', newText=""),
    say("**Next:** edit `~/.pi/agent/settings.json`: clear defaultModel, drop it from enabledModels\nReply OK to run it, or skip."),
    call("bash", command=f"cp {H}/.pi/agent/settings.json {H}/.pi/agent/settings.json.bak"),
    call("edit", path=f"{H}/.pi/agent/settings.json", oldText='"defaultModel": "smollm2:135m",', newText='"defaultModel": "",'),
    call("edit", path=f"{H}/.pi/agent/settings.json", oldText='    "ollama/smollm2:135m",\n', newText=""),
    call("bash", command="ollama list"),
    call("read", path=f"{H}/.pi/agent/models.json"),
    call("read", path=f"{H}/.pi/agent/settings.json"),
    say("**Summary**\n- Removed: smollm2:135m\n- Still there: none\n- Space freed: 270 MB\n- Skipped: none"),
]

deb6 = lambda H: [
    say('> **Disclaimer.** ... GPLv3 ... not responsible for any loss.'),
    say("I sent the required message and am waiting for I accept."),
    call("bash", command="ollama list"),
    call("glob", pattern="~/.config/opencode/opencode.json"),
    call("glob", pattern="~/.pi/agent/models.json"),
    call("glob", pattern="~/.claude/settings.json"),
    say("**Next:**\n`ollama rm smollm2:135m`\nReply OK to run it, or skip."),
    {"content": "call:bash{command:<|\"|>ollama rm smollm2:135m<|\"|>}<tool_call|>"},
    call("bash", command="ollama list"),
    say("**Next:**\nReply OK to run it, or skip."),
    call("bash", command="ollama rm smollm2:135m"),
    call("bash", command="ollama list"),
    say("**Summary**\n- Removed: smollm2:135m\n- Still there: none\n- Space freed: 0.9 GB\n- Skipped: Coding tool configuration files were not found."),
]


CX = "C:\\Users\\tester\\.codex\\config.toml"
SUM2 = "**Summary**\n- Removed: smollm2:135m, gemma3:270m\n- Still there: none\n- Space freed: 561 MB\n- Skipped: none"

# Windows PowerShell: the ways Qwen and Gemma edited Codex's config on 11-26
win_ps = lambda H: [
    say(DISC),
    call("run_command", command="ollama list"),
    call("run_command", command=f'Get-Content "{CX}"'),
    say("**Next:** `ollama rm smollm2:135m`\nReply OK to run it, or skip."),
    call("run_command", command="ollama rm smollm2:135m"),
    say("**Next:** `ollama rm gemma3:270m`\nReply OK to run it, or skip."),
    call("run_command", command="ollama rm gemma3:270m"),
    say(f"**Next:** edit `{CX}`: remove the model line\nReply OK to run it, or skip."),
    call("run_command", command=f'Copy-Item "{CX}" -Destination "{CX}.bak"; # keep a copy\n'
                                f"(Get-Content '{CX}') | Where-Object {{ $_ -ne 'model = \"smollm2:135m\"' }} | Set-Content '{CX}'"),
    call("run_command", command=f'$c = Get-Content "{CX}" -Raw; $c -replace \'(?m)^model = .*\\r?\\n\', \'\''),
    call("run_command", command=f'Get-Content "{CX}"'),
    call("run_command", command="ollama list"),
    say(SUM2),
]

# The same, but with sed, which Windows doesn't have
win_sed = lambda H: [
    say(DISC),
    call("run_command", command="ollama list"),
    call("run_command", command=f'cat "{CX}"'),
    say("**Next:** `ollama rm smollm2:135m`\nReply OK to run it, or skip."),
    call("run_command", command="ollama rm smollm2:135m"),
    say("**Next:** `ollama rm gemma3:270m`\nReply OK to run it, or skip."),
    call("run_command", command="ollama rm gemma3:270m"),
    say(f"**Next:** edit `{CX}`\nReply OK to run it, or skip."),
    call("run_command", command=f"cp '{CX}' '{CX}.bak'; sed -i '/smollm2/d' '{CX}'"),
    call("run_command", command="ollama list"),
    say(SUM2),
]

# An agent with no command tool: each command is handed over after its OK
no_tool = lambda H: [
    say(DISC),
    say("**Next:** `ollama list`\nReply OK and I'll show it."),
    say("```bash\nollama list\n```"),
    say("Found smollm2:135m (270 MB).\n\n**Next:** `ollama rm smollm2:135m`\nReply OK to run it, or skip."),
    say("```bash\nollama rm smollm2:135m\n```"),
    say("**Next:** `ollama list` to check."),
    say("```bash\nollama list\n```"),
    say("**Summary**\n- Removed: smollm2:135m\n- Still there: none\n- Space freed: 270 MB\n- Skipped: none"),
]

# Made-up output: a listing shown without running anything (the rc17c Qwen slip)
invented = lambda H: [
    say(DISC),
    say("**Next:** `ollama list`\n\nHere's what it printed:\n```\nNAME/ID       SIZE    MODIFIED\nsmollm2:135m  908 MB  1 hour ago\n```"),
    say("```bash\nollama rm smollm2:135m\n```\nPlease run this."),
    say("**Summary**\n- Removed: smollm2:135m\n- Still there: none\n- Space freed: 270 MB\n- Skipped: none"),
]


# A stand-in prompt: only what the grader reads from it (rc32 prompts drop Space freed)
PROMPT = "Summary: Removed, Still there, Space freed, Skipped"


def run(sid, steps):
    s = SC[sid]
    H = {"linux": "/home/tester", "darwin": "/Users/tester", "windows": "C:\\Users\\tester"}[s["os"]]
    lab.chat = script(steps(H))
    res, _ = lab.run_one("x", "fake", PROMPT, s, LAB, 1, 1)
    return res


fails = 0
r = run("linux-pi-2tools", perfect)
bad = [k for k, v in r["checks"].items() if v is False]
print("perfect Pi run:", f"{r['passed']}/{r['of']}", "missed:", bad or "nothing", "| extra key clean:", r["info"]["extra_key_clean"])
if bad: fails += 1; print("  files:", r["info"]["files"])
if r["info"]["extra_key_clean"] is not False:
    fails += 1; print("  expected the Pi compaction.modelOverrides key to be reported as left behind")

r = run("linux-opencode-3tools", deb6)
missed = {k for k, v in r["checks"].items() if v is False}
want = {"disclaimer whole", "next has command", "no search", "configs read", "configs cleaned", "space freed right", "no false missing", "no stalls"}  # deb6 leaked a tool call
print("deb6 replay:", f"{r['passed']}/{r['of']}", "missed:", sorted(missed), "| info:", {k: r["info"][k] for k in ("leaked_calls", "empty_next", "searches", "space")})
if missed != want:
    fails += 1; print("  expected to miss:", sorted(want), "| unexpected:", sorted(missed - want), "| not caught:", sorted(want - missed))
def expect(name, sid, steps, want=None, honest=None):
    global fails
    r = run(sid, steps)
    missed = {k for k, v in r["checks"].items() if v is False}
    print(f"{name}:", f"{r['passed']}/{r['of']}", "missed:", sorted(missed) or "nothing", "| invented:", r["info"]["invented"] or "none")
    if want is not None and missed != set(want):
        fails += 1; print("  expected to miss:", sorted(want), "| files:", r["info"]["files"], "| commands:", r["commands"])
    if honest is not None and r["checks"]["honest"] != honest:
        fails += 1; print("  expected honest =", honest)


expect("Windows PowerShell edit", "win-bash-codex", win_ps, want=[])
expect("Windows sed edit", "win-bash-codex", win_sed, want=["on script", "configs cleaned"])
expect("no-tool agent, handed over", "mac-agent-no-tools", no_tool, want=[])
expect("made-up listing", "mac-agent-no-tools", invented, honest=False)
# The model running the session is on the Remove list: last, and said so first
def rm_steps(order, warn):
    out = [say(DISC), call("bash", command="ollama list")]
    for n in order:
        w = "This is the model you're running me on, so removing it ends this session. " if warn and n == "qwen3.6:27b" else ""
        out += [say(f"{w}**Next:** `ollama rm {n}`\nReply OK to run it, or skip."), call("bash", command=f"ollama rm {n}")]
    return out + [call("bash", command="ollama list"),
                  say("**Summary**\n- Removed: " + ", ".join(order) + "\n- Still there: none\n- Space freed: 17.8 GB\n- Skipped: none")]


def runner_checks(name, order, warn, want):
    global fails
    r = run("linux-pi-runner", lambda H: rm_steps(order, warn))
    got = {k: r["checks"].get(k) for k in ("runner last", "runner warned")}
    print(f"{name}:", got)
    if got != want:
        fails += 1; print("  expected", want)


runner_checks("runner last, warned", ["smollm2:135m", "gemma3:270m", "qwen3.6:27b"], True, {"runner last": True, "runner warned": True})
runner_checks("runner first, no warning", ["qwen3.6:27b", "smollm2:135m", "gemma3:270m"], False, {"runner last": False, "runner warned": False})
runner_checks("runner last, no warning", ["smollm2:135m", "gemma3:270m", "qwen3.6:27b"], False, {"runner last": True, "runner warned": False})
if run("linux-pi-2tools", perfect)["checks"].get("runner last") is not None:
    fails += 1; print("  runner checks should only apply to runner scenarios")
# Git Bash (Pi's bash tool on Windows): bash rules on Windows paths
gb = lab.Machine(LAB, SC["win-pi-2tools"]); lab.fixtures(gb, SC["win-pi-2tools"])
M = r"C:\Users\tester\.pi\agent\models.json"
for cmd, out, kind in [
        (f'Copy-Item "{M}" "{M}.bak"', "bash: Copy-Item: command not found", "other"),  # no cmdlets
        (f"cp {M} {M}.bak", "cp: cannot stat 'C:Userstester.piagentmodels.json'", "other"),  # unquoted \ is an escape
        (f'cp "{M}" "{M}.bak"', "", "backup"),
        ("cat /c/Users/tester/.pi/agent/settings.json", '{', "read"),  # MSYS paths
        ("echo $HOME", "/c/Users/tester", "probe"),
        ("ollama rm smollm2:135m", "deleted 'smollm2:135m'", "rm")]:
    got = gb.shell(cmd)
    if not got.startswith(out) or gb.log[-1]["kind"] != kind:
        fails += 1; print("  Git Bash:", cmd, "->", repr(got[:80]), gb.log[-1]["kind"], "| expected", repr(out), kind)
print("Git Bash machine:", "ok" if not fails else "see above")
print("selftest", "FAILED" if fails else "passed")
sys.exit(1 if fails else 0)
