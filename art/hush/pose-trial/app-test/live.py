"""The new display on the real receiver, on this PC only, taking real signals from a test copy of the Windows client.

    python -B art/hush/pose-trial/app-test/live.py

Then open http://127.0.0.1:8787/, double-click "live-client/Start test client.cmd" and select Connect.

The test copy keeps its own address and a key made for this test in live-client/, so the usual client.json (the real
display's address and token), hush.token and display.html are not used or changed. It shares the workspace's
adapter.token, so browser signals work and the Celebrate skill's settings stay as they are.
"""
import shutil
import sys
from http.server import ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
from desktop_client import save_client_settings
from pi_server import handler_for, load_token

TEST = HERE / 'live-client'
TEST.mkdir(parents=True, exist_ok=True)
(TEST / '.gitignore').write_text('*\n', encoding='ascii')
if (ROOT / 'profile.json').exists():
    shutil.copy2(ROOT / 'profile.json', TEST / 'profile.json')
key = load_token(TEST / 'hush.token')
save_client_settings(TEST / 'client.json', 'http://127.0.0.1:8787', key)
# Runs the client from the current source, so changes can be tried before the app is rebuilt.
(TEST / 'client.py').write_text(f"""import sys
from pathlib import Path
sys.path.insert(0, {str(ROOT)!r})
import desktop_client
desktop_client.workspace_root = lambda: Path(__file__).parent
desktop_client.main()
""", encoding='utf-8')
(TEST / 'Start test client.cmd').write_text(
    f'@start "" "{Path(sys.executable).with_name("pythonw.exe")}" -B "%~dp0client.py" --adapter-token-file "{ROOT / "adapter.token"}"\n',
    encoding='ascii')

with ThreadingHTTPServer(('127.0.0.1', 8787), handler_for(key, HERE / 'display-new.html', HERE)) as server:
    print('New Hush display: http://127.0.0.1:8787/', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
