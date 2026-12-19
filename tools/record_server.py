# Serves sg90_assembly_page/ on localhost and saves POSTed recordings to video/.
# Run: python3 tools/record_server.py   then open http://localhost:8766/animate.html?rec=1
import http.server, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(ROOT, 'sg90_assembly_page')
OUT = os.path.join(ROOT, 'video')
os.makedirs(OUT, exist_ok=True)

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=PAGE, **k)
    def do_POST(self):
        m = re.match(r'^/save\?name=([\w.-]+)$', self.path)
        if not m:
            self.send_error(404); return
        n = int(self.headers.get('Content-Length', 0))
        with open(os.path.join(OUT, m.group(1)), 'wb') as f: f.write(self.rfile.read(n))
        print('saved', m.group(1), n, flush=True)
        self.send_response(200); self.end_headers(); self.wfile.write(b'ok')

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8766
http.server.ThreadingHTTPServer(('127.0.0.1', port), H).serve_forever()
