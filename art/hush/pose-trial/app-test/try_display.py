"""The new display with made-up signals, on this PC only: python -B try_display.py [port]
/ is the display, /try has it with buttons. It uses the receiver's own state code but its own memory: the real receiver, client and Pi are not contacted."""
import json
import mimetypes
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from uuid import uuid4

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[3]))
sys.dont_write_bytecode = True
from pi_server import DisplayState

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8793
live = DisplayState()
now = {'state': 'quiet'}
WORDS = {'input': 'Please tidy the example report', 'reply': 'The example report is ready', 'celebrate': 'Made-up celebration'}
FILES = {'hush.js', 'daylight.js', 'clips.json'}


def tell(state=None, kind=None):
    now['state'] = state or now['state']
    signals, extra = [], {}
    if kind:
        n = uuid4().hex
        signals = [{'id': n, 'kind': 'activity' if kind == 'celebrate' else kind}]
        extra = dict(summaries={n: WORDS[kind]}, apps={n: 'chrome'}, effects={n: 'celebrate'} if kind == 'celebrate' else {})
    live.update({'state': now['state'], 'signals': signals}, telemetry={'cpu': 23, 'memory': 41}, **extra)


def keep():
    while True:
        tell()
        time.sleep(4)


class Page(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def send(self, body, kind, code=200):
        self.send_response(code)
        self.send_header('Content-Type', kind)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-cache')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        p = self.path.split('?')[0]
        if p in ('/', '/try'):
            return self.send((H / {'/': 'display-new.html', '/try': 'try.html'}[p]).read_bytes(), 'text/html; charset=utf-8')
        if p == '/api/state':
            return self.send(json.dumps(live.snapshot(include_summaries=True)).encode(), 'application/json')
        name = p.removeprefix('/hush/')
        f = H / name
        if p.startswith('/hush/') and '..' not in name and (name in FILES or name.startswith(('packs/', 'stills/'))) and f.is_file():
            return self.send(f.read_bytes(), mimetypes.guess_type(name)[0] or 'application/octet-stream')
        self.send(b'{}', 'application/json', 404)

    def do_POST(self):
        d = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))) or b'{}')
        if self.headers.get('Sec-Fetch-Site', 'same-origin') != 'same-origin' or d.get('kind') not in (None, *WORDS) or d.get('state') not in (None, 'quiet', 'working', 'attention', 'landed'):
            return self.send(b'{}', 'application/json', 400)
        tell(d.get('state'), d.get('kind'))
        self.send(b'{}', 'application/json')

    def log_message(self, *_):
        pass


threading.Thread(target=keep, daemon=True).start()
print(f'http://127.0.0.1:{PORT}/try', flush=True)
ThreadingHTTPServer(('127.0.0.1', PORT), Page).serve_forever()
