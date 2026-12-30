"""Serves the test page on this PC only: python serve.py [port] [receiver address]
/state passes on the receiver's public state, read only, so the page can follow the real signals. Nothing is sent to the receiver."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import sys
import urllib.request

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8792
RECEIVER = sys.argv[2] if len(sys.argv) > 2 else 'http://127.0.0.1:8787'


class Page(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path != '/state':
            return super().do_GET()
        try:
            with urllib.request.urlopen(RECEIVER + '/api/state', timeout=2) as r:
                d = json.load(r)
            code, body = 200, {'state': d['state'], 'replies': [s['sequence'] for s in d.get('signals', []) if s.get('source') == 'reply'], 'stream': d.get('stream')}
        except Exception:
            code, body = 502, {'error': 'no receiver'}
        body = json.dumps(body).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_):
        pass


print(f'http://127.0.0.1:{PORT}/', flush=True)
ThreadingHTTPServer(('127.0.0.1', PORT), partial(Page, directory=str(Path(__file__).resolve().parent))).serve_forever()
