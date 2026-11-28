// Render one cleanup prompt per lab scenario, exactly as the app builds it.
//
//   node lab/gen-prompts.mjs <app URL> <scenarios.json> <out dir>
//
// Opens the app headless (with ?untested=1, so every coding tool can be
// ticked), then for each scenario swaps in pretend cards, the OS and the
// Instructions options, and saves buildInstructions().text to
// <out dir>/<scenario id>.md. Nothing touches the app's deck: the cards only
// live in the page. Run it against a throwaway copy of the app anyway
// (lab/run.sh builds one from a ShuffLLM checkout, on its own port and data folder).
// LAB_AB='{"absPaths":false}' sets the page's PROMPT_AB switches (rc17 A/B),
// when the app in this checkout has them.
// Needs Node 22+ and Chrome or Chromium (CHROME=path to override).
import { spawn, execSync } from 'node:child_process';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createHash } from 'node:crypto';

const [base, scenFile, outDir] = process.argv.slice(2);
if (!base || !scenFile || !outDir) { console.error('usage: node lab/gen-prompts.mjs <app URL> <scenarios.json> <out dir>'); process.exit(2); }
const lab = JSON.parse(readFileSync(scenFile, 'utf8'));
mkdirSync(outDir, { recursive: true });
const sleep = ms => new Promise(r => setTimeout(r, ms));

const candidates = [process.env.CHROME,
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser', '/snap/bin/chromium',
  'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'].filter(Boolean);
const chromePath = candidates.find(p => existsSync(p));
if (!chromePath) { console.error('no Chrome or Chromium found; set CHROME=/path/to/chrome'); process.exit(2); }
const profile = chromePath.startsWith('/snap/')
  ? join(process.env.HOME, 'snap/chromium/common', `cdp-lab-${process.pid}`)
  : mkdtempSync(join(tmpdir(), 'cdp-lab-'));
const chrome = spawn(chromePath, ['--headless=new', `--user-data-dir=${profile}`, '--remote-debugging-port=0', '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const stop = async () => {
  try { chrome.kill(); } catch (e) {}
  if (process.platform !== 'win32') { try { execSync(`pkill -9 -f -- "--user-data-di[r]=${profile}"`); } catch (e) {} }
  await sleep(500);
  try { rmSync(profile, { recursive: true, force: true }); } catch (e) {}
};

// A scenario's pretend cards: Ollama models with the size the deck shows
// (the "listed" size, which differs on purpose from what `ollama list` prints)
function cards(s) {
  const info = n => lab.ollama[n] || { id: '000000000000', size: '100 MB', listed_gb: 0.1 };
  const card = (n, approved) => ({ id: Math.floor(Math.random() * 1e9), name: n, provider: 'Ollama', quant: info(n).quant || 'Q4_K_M',
    size_gb: info(n).listed_gb, approved, notes: '', seed_key: `ollama:${n}`, model_path: '', caps: [], rating: 0 });
  return [...s.remove.map(n => card(n, false)), ...(s.keep || []).map(n => card(n, true))];
}

try {
  let port;
  for (let i = 0; i < 150 && !port; i++) { await sleep(200); const f = join(profile, 'DevToolsActivePort'); if (existsSync(f)) port = readFileSync(f, 'utf8').split('\n')[0]; }
  if (!port) throw new Error('Chrome did not start');
  const page = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page');
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise((ok, bad) => { ws.addEventListener('open', ok); ws.addEventListener('error', bad); });
  let id = 0; const pending = new Map(), errors = [];
  ws.addEventListener('message', e => {
    const m = JSON.parse(e.data);
    if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
  });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  const ev = async x => {
    const r = (await send('Runtime.evaluate', { expression: x, returnByValue: true, awaitPromise: true })).result;
    if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || 'page error');
    return r.result?.value;
  };
  await send('Runtime.enable');
  await send('Page.navigate', { url: base + '/about.html' }); await sleep(800);
  await ev(`localStorage.clear(); localStorage.setItem('tourSeen','1'); 1`);
  await send('Page.navigate', { url: base + '/?untested=1' });
  for (let i = 0; i < 60; i++) { await sleep(250); try { if (await ev(`typeof buildInstructions === 'function' && typeof models !== 'undefined'`)) break; } catch (e) {} }
  await ev(`openInstructions().then(() => 1)`); await sleep(800);
  const known = await ev(`(codingTools || []).map(t => t.id)`);

  const index = [];
  for (const s of lab.scenarios) {
    const bad = (s.tools || []).filter(t => !known.includes(t));
    if (bad.length) throw new Error(`${s.id}: unknown coding tools ${bad.join(', ')}`);
    const o = { files: 'delete', mode: 'agent', confirm: true, keep: true, ...(lab.defaults?.prompt || {}), ...(s.prompt || {}) };
    const text = await ev(`(() => {
      localStorage.setItem('instrTools', ${JSON.stringify(JSON.stringify(s.tools || []))});
      models = ${JSON.stringify(cards(s))};
      instrMachine = '';
      instrContext.os = ${JSON.stringify(s.os)};
      instrContext.docker = false;
      instrContext.self = new Set();
      instrContext.hostname = 'lab-pc'; // lab.py answers \`hostname\` with the same name
      instrContext.home = ${JSON.stringify(s.home || process.env.LAB_HOME || { linux: '/home/tester', darwin: '/Users/tester', windows: 'C:\\Users\\tester' }[s.os])};
      if (typeof PROMPT_AB !== 'undefined') Object.assign(PROMPT_AB, ${process.env.LAB_AB || '{}'});
      const pick = (name, v) => { const r = document.querySelector('input[name="' + name + '"][value="' + v + '"]'); if (!r) throw new Error('no ' + name + ' ' + v); r.checked = true; };
      pick('instrFiles', ${JSON.stringify(o.files)});
      pick('instrMode', ${JSON.stringify(s.mode)});
      document.getElementById('instrConfirm').checked = ${!!o.confirm};
      document.getElementById('instrKeep').checked = ${!!o.keep};
      document.getElementById('instrReply').checked = false;
      if (typeof fillRunner === 'function') { // "Running this with" (rebrand rc22+): the scenario's runner, else none
        fillRunner();
        const run = ${JSON.stringify(s.runner || {})};
        document.getElementById('instrRunTool').value = run.tool || '';
        document.getElementById('instrRunModel').value = run.model ? String(models.find(m => m.name === run.model).id) : '';
        if (run.tool && document.getElementById('instrRunTool').value !== run.tool) throw new Error('no coding tool ' + run.tool);
      } else if (${JSON.stringify(!!s.runner)}) throw new Error('this app has no "Running this with" picker');
      return buildInstructions().text;
    })()`);
    writeFileSync(join(outDir, `${s.id}.md`), text);
    index.push({ id: s.id, sha: createHash('sha256').update(text).digest('hex').slice(0, 12), lines: text.split('\n').length, chars: text.length });
  }
  writeFileSync(join(outDir, 'index.json'), JSON.stringify(index, null, 1));
  console.log(`saved ${index.length} prompts to ${outDir} (${Math.round(index.reduce((a, x) => a + x.chars, 0) / index.length)} chars on average)`);
  if (errors.length) { console.error('page errors:\n' + errors.join('\n')); process.exitCode = 1; }
  ws.close();
} catch (e) {
  console.error('FAILED:', e.message); process.exitCode = 1;
} finally {
  await stop();
}
