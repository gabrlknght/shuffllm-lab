# Dry runs: answers Ollama's port (127.0.0.1:11434) by forwarding /v1 to $UPSTREAM
# (default FastFlowLM, 127.0.0.1:8000) with every model mapped to $FLM_MODEL.
import http.server, json, os, urllib.request
FLM, MODEL = os.environ.get("UPSTREAM", "http://127.0.0.1:8000"), os.environ["FLM_MODEL"]
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _send(self, code, body, ctype="application/json"):
        self.send_response(code); self.send_header("content-type", ctype); self.send_header("content-length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path.startswith("/api/tags"):
            return self._send(200, json.dumps({"models": [{"name": os.environ["TEST_MODEL"], "model": os.environ["TEST_MODEL"]}]}).encode())
        if self.path.startswith("/v1/models"):
            return self._send(200, json.dumps({"object": "list", "data": [{"id": os.environ["TEST_MODEL"], "object": "model"}]}).encode())
        if self.path in ("/", "/api/version"): return self._send(200, b'{"version":"0.40.2"}')
        self._send(404, b"{}")
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("content-length", 0)))
        if not self.path.startswith("/v1/"): return self._send(404, b"{}")
        d = json.loads(body or b"{}"); d["model"] = MODEL
        req = urllib.request.Request(FLM + self.path, data=json.dumps(d).encode(), headers={"content-type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=1800) as r:
                data = r.read(); self._send(r.status, data, r.headers.get("content-type", "application/json"))
        except urllib.error.HTTPError as e:
            self._send(e.code, e.read())
http.server.ThreadingHTTPServer(("127.0.0.1", 11434), H).serve_forever()
