"""Local HTTP server, 127.0.0.1 only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import DEMO_INPUT, plan
from .web import page_html

def make_server(port=12380):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass
        def _send(self, code, ctype, body):
            data = body.encode()
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        def do_GET(self):
            if self.path == "/api/health":
                self._send(200, "application/json", json.dumps({"ok": True, "agente": "ara1238", "porta": 12380}))
            elif self.path == "/api/demo":
                self._send(200, "application/json", json.dumps({"input": DEMO_INPUT, "result": plan(DEMO_INPUT)}))
            elif self.path in ("/", "/index.html"):
                self._send(200, "text/html; charset=utf-8", page_html())
            else:
                self._send(404, "application/json", json.dumps({"error": "not found"}))
        def do_POST(self):
            if self.path != "/api/plan":
                return self._send(404, "application/json", json.dumps({"error": "not found"}))
            try:
                length = int(self.headers.get("Content-Length", 0))
                if length > 1_000_000:
                    raise ValueError("body too large")
                data = json.loads(self.rfile.read(length) or b"{}")
                self._send(200, "application/json", json.dumps(plan(data)))
            except Exception as e:
                self._send(400, "application/json", json.dumps({"error": str(e)}))
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)

def serve():
    print("ARA 1238 Maintenance Assistant at http://127.0.0.1:12380")
    make_server().serve_forever()
