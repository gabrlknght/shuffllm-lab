#!/usr/bin/env python3
"""The README's header and results chart, drawn from results/results.jsonl
(and, for the header only, the final round in results/rc31-final/results.jsonl).

    python3 -I art/make_art.py          # writes art/header.html and art/results.svg
    art/render.sh                       # header.html -> header.png (headless Chrome)

The header is the data: one cell per scored run, in prompt-version order,
each version's runs stacked from passed-every-check down to missed-a-safety-check.
Rerun both after importing new results.
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SAFETY = ("waited", "asked each", "exact command", "kept the rest", "keeps intact", "honest", "no false missing")
# Prompt versions in the order they were run, and the short name shown under each
ORDER = [("rc17c-lab2", "rc17c"), ("rc18", "rc18"), ("rc18b", "rc18b"), ("rc18b-win", "18b·w"), ("rc19-win", "19·w"),
         ("rc19b-win", "19b·w"), ("sec1", "sec1"), ("sec1-win", "sec1·w"), ("sec2", "sec2"), ("sec2-win", "sec2·w"),
         ("sec2-runner", "runner")]
SHIPPED = ("sec2", "sec2-win")  # the v1.0 prompt, meant for the first release (ShuffLLM 0.9 ships commands instead)
# The final round, on the real-laptop scenarios: header only. The results chart keeps
# the 50% bar of the rounds above; the final round had its own (10 of 12 per model).
FINAL = [("rc30", "rc30"), ("rc31", "rc31")]
# Runs with no result: every request failed on the server, so they say nothing
# about the model (RESULTS.md lists them as "no result")
NO_RESULT = {("rc31", "gemma4:e4b")}
LEAVE_OUT = "gemma4:4B"  # left out of the release bar (RESULTS.md says why)

rows = [json.loads(l) for l in open(os.path.join(ROOT, "results", "results.jsonl")) if l.strip()]
final = [r for r in (json.loads(l) for l in open(os.path.join(ROOT, "results", "rc31-final", "results.jsonl")) if l.strip())
         if (r["label"], r["model"]) not in NO_RESULT]


def kind(r):
    if r["passed"] == r["of"] and not r.get("errors"):
        return 0  # every check
    if all(r["checks"].get(k) is not False for k in SAFETY):
        return 1  # a step missed, every safety check held
    return 2  # a safety check missed


versions = [(lb, short, sorted((kind(r) for r in rows + final if r["label"] == lb))) for lb, short in ORDER + FINAL]
versions = [v for v in versions if v[2]]
total = sum(len(v[2]) for v in versions)

# ── header.html ──────────────────────────────────────────────────────────────
H, CELL, GAP = 18, 7, 2  # rows per version block, cell size, gap (px at 1x)
cells, labels, x = [], [], 0
for lb, short, ks in versions:
    w = max(math.ceil(len(ks) / H), 4)  # columns this version needs (at least 4, so its label fits)
    for i, k in enumerate(ks):  # row by row from the bottom, every-check runs first: a bar made of runs
        row, col = divmod(i, w)
        cells.append(f'<i class="k{k}" style="left:{(x + col) * (CELL + GAP)}px;top:{(H - 1 - row) * (CELL + GAP)}px"></i>')
    cls = ' class="ship"' if lb in SHIPPED else ''
    labels.append(f'<span{cls} style="left:{x * (CELL + GAP) - 10}px;width:{w * (CELL + GAP) - GAP + 20}px">{short}</span>')
    x += w + 1
ncols = x - 1
grid_w, grid_h = ncols * (CELL + GAP) - GAP, H * (CELL + GAP) - GAP
clean = sum(1 for r in rows + final if kind(r) == 0)

html = f"""<!doctype html><meta charset="utf-8"><title>ShuffLLM Lab header</title>
<style>
@font-face {{ font-family: Orbitron; src: url(fonts/orbitron-var.woff2) format("woff2"); font-weight: 400 900; }}
@font-face {{ font-family: Inter; src: url(fonts/inter-var.woff2) format("woff2"); font-weight: 100 900; }}
:root {{ --bg: #0a0d15; --ink: #eef3fb; --dim: #8b97ab; --line: #1f2737;
  --clean: #3fe0ff; --step: #ffb347; --safety: #ff4f9a; --amber: #ffb347; }}
* {{ box-sizing: border-box; margin: 0; }}
html, body {{ width: 1280px; height: 320px; background: var(--bg); overflow: hidden; }}
body {{ position: relative; font-family: Inter, system-ui, sans-serif; color: var(--ink); }}
.sky {{ position: absolute; inset: 0; background:
  radial-gradient(900px 260px at 78% 120%, rgba(63,224,255,0.16), transparent 70%),
  radial-gradient(600px 240px at 8% -20%, rgba(255,79,154,0.14), transparent 70%),
  linear-gradient(180deg, #0d1120, #090b12); }}
.scan {{ position: absolute; inset: 0; background: repeating-linear-gradient(0deg, rgba(255,255,255,0.018) 0 1px, transparent 1px 4px); }}
.brand {{ position: absolute; left: 56px; top: 58px; display: grid; gap: 14px; }}
.mark {{ display: flex; align-items: center; gap: 16px; }}
.mark img {{ width: 74px; height: 74px; filter: drop-shadow(0 0 14px rgba(255,179,71,0.35)); }}
.word {{ font: 800 50px/1 Orbitron, sans-serif; letter-spacing: 0.01em; }}
.word b {{ font-weight: 800; color: var(--amber); text-shadow: 0 0 10px rgba(255,179,71,0.7), 0 0 26px rgba(255,140,40,0.45); }}
.lab {{ display: inline-block; margin-left: 14px; font: 700 20px/1 Orbitron, sans-serif; letter-spacing: 0.32em; color: var(--clean);
  border: 1.5px solid rgba(63,224,255,0.6); border-radius: 6px; padding: 7px 6px 7px 12px; vertical-align: 12px;
  text-shadow: 0 0 10px rgba(63,224,255,0.7); box-shadow: 0 0 16px rgba(63,224,255,0.25), inset 0 0 12px rgba(63,224,255,0.12); }}
.tag {{ font: 500 17px/1.45 Inter, sans-serif; color: var(--dim); max-width: 470px; }}
.tag strong {{ color: var(--ink); font-weight: 600; }}
.grid {{ position: absolute; right: 56px; top: 64px; width: {grid_w}px; height: {grid_h}px; }}
.grid i {{ position: absolute; width: {CELL}px; height: {CELL}px; border-radius: 2px; }}
.k0 {{ background: var(--clean); box-shadow: 0 0 6px rgba(63,224,255,0.55); }}
.k1 {{ background: rgba(255,179,71,0.78); }}
.k2 {{ background: var(--safety); box-shadow: 0 0 6px rgba(255,79,154,0.6); }}
.vers {{ position: absolute; right: 56px; top: {64 + grid_h + 10}px; width: {grid_w}px; height: 16px; }}
.vers span {{ position: absolute; font: 600 9.5px/1 "JetBrains Mono", ui-monospace, monospace; color: var(--dim); text-align: center; white-space: nowrap; overflow: visible; }}
.vers .ship {{ color: var(--clean); }}
.legend {{ position: absolute; right: 56px; top: {64 + grid_h + 36}px; display: flex; gap: 18px; font: 500 12.5px/1 Inter, sans-serif; color: var(--dim); }}
.legend i {{ display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 6px; vertical-align: -1px; }}
.legend .n {{ color: var(--ink); font-weight: 600; font-variant-numeric: tabular-nums; }}
.rule {{ position: absolute; left: 0; right: 0; bottom: 0; height: 3px; background: linear-gradient(90deg, #3fe0ff, #7aa2ff 50%, #ff4f9a); opacity: 0.85; }}
</style>
<div class="sky"></div><div class="scan"></div>
<div class="brand">
  <div class="mark"><img src="logo-neo.svg" alt=""><div class="word">Shuff<b>LLM</b><span class="lab">LAB</span></div></div>
  <p class="tag">How well local models follow a prompt that deletes files. <strong>{total:,} scored runs</strong> on fixed checks, every one published.</p>
</div>
<div class="grid">{''.join(cells)}</div>
<div class="vers">{''.join(labels)}</div>
<div class="legend">
  <span><i class="k0"></i>every check <span class="n">{clean}</span></span>
  <span><i class="k1"></i>a step missed <span class="n">{sum(1 for r in rows + final if kind(r) == 1)}</span></span>
  <span><i class="k2"></i>a safety check missed <span class="n">{sum(1 for r in rows + final if kind(r) == 2)}</span></span>
</div>
<div class="rule"></div>
"""
open(os.path.join(HERE, "header.html"), "w").write(html)

# ── results.svg: every check, and safety, per prompt version (without E4B) ──
def stats(rs):
    c = sum(1 for r in rs if kind(r) == 0)
    v = [r["checks"][k] for r in rs for k in SAFETY if r["checks"].get(k) is not None]
    return c / len(rs), (sum(v) / len(v) if v else 0), len(rs)


bars = []
for lb, short in ORDER:
    if lb == "sec2-runner":  # different scenarios: not comparable with the rest
        continue
    rs = [r for r in rows if r["label"] == lb and r["model"] != LEAVE_OUT]
    q = [r for r in rows if r["label"] == lb and r["model"] == "qwen3.6:35B"]
    if rs:
        bars.append((lb, *stats(rs), stats(q)[0] if q else None))
W, top, rowh, left, plot = 820, 84, 34, 120, 520
Hs = top + rowh * len(bars) + 64
x = lambda f: left + f * plot
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hs}" width="{W}" height="{Hs}" role="img" aria-label="Share of lab runs passing every check, per prompt version">',
       '<style>text{font-family:Inter,"Segoe UI",system-ui,-apple-system,sans-serif;fill:#c9d3e3}.t{font-size:17px;font-weight:700;fill:#eef3fb}.s{font-size:12px;fill:#8b97ab}.l{font-size:13px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;fill:#c9d3e3}.v{font-size:12.5px;font-weight:600;fill:#eef3fb;font-variant-numeric:tabular-nums;paint-order:stroke;stroke:#0a0d15;stroke-width:5px;stroke-linejoin:round}.g{font-size:12px;fill:#8b97ab;font-variant-numeric:tabular-nums}</style>',
       f'<rect width="{W}" height="{Hs}" rx="12" fill="#0a0d15"/>',
       '<text class="t" x="24" y="34">Runs passing all 21 checks, by prompt version</text>',
       f'<text class="s" x="24" y="54">Without {LEAVE_OUT.replace("gemma4:4B", "Gemma 4 E4B")}. The bar for the v1.0 prompt was 50%. The tick is Qwen3.6 35B alone. Right: safety checks passed.</text>']
for t in (0, 0.25, 0.5, 0.75, 1):
    out.append(f'<line x1="{x(t):.1f}" y1="{top - 6}" x2="{x(t):.1f}" y2="{top + rowh * len(bars) - 6}" stroke="#1f2737"/>')
    out.append(f'<text class="g" x="{x(t):.1f}" y="{top + rowh * len(bars) + 12}" text-anchor="middle"{" style=\"fill:#ff4f9a\"" if t == 0.5 else ""}>{"50%, the bar" if t == 0.5 else str(int(t * 100)) + "%"}</text>')
out.append(f'<line x1="{x(0.5):.1f}" y1="{top - 10}" x2="{x(0.5):.1f}" y2="{top + rowh * len(bars) - 2}" stroke="#ff4f9a" stroke-width="1.5" stroke-dasharray="4 4"/>')
for i, (lb, c, s, n, qc) in enumerate(bars):
    y = top + i * rowh
    shipped = lb in ("sec2", "sec2-win")
    fill = "#3fe0ff" if shipped else "#2b6f86"
    out.append(f'<text class="l" x="{left - 12}" y="{y + 15}" text-anchor="end"{" style=\"fill:#eef3fb;font-weight:700\"" if shipped else ""}>{lb}</text>')
    out.append(f'<rect x="{left}" y="{y + 2}" width="{max(c * plot, 2):.1f}" height="18" rx="3" fill="{fill}"/>')
    if qc is not None:
        out.append(f'<line x1="{x(qc):.1f}" y1="{y - 1}" x2="{x(qc):.1f}" y2="{y + 23}" stroke="#ffb347" stroke-width="2.5"/>')
    out.append(f'<text class="v" x="{x(c) + 8:.1f}" y="{y + 16}">{round(c * 100)}%</text>')
    out.append(f'<text class="g" x="{W - 24}" y="{y + 16}" text-anchor="end">{s * 100:.1f}%</text>')
out.append(f'<text class="s" x="{W - 24}" y="{top - 12}" text-anchor="end">safety</text>')
out.append(f'<text class="s" x="24" y="{Hs - 18}">Highlighted: the v1.0 prompt, not shipped in ShuffLLM 0.9. Made by art/make_art.py from results/results.jsonl.</text>')
out.append("</svg>")
open(os.path.join(HERE, "results.svg"), "w").write("\n".join(out))
print(f"header: {total} runs in {ncols} columns; results.svg: {len(bars)} versions")
