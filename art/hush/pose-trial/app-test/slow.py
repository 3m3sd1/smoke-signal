"""The test page in a browser starved of processor time: python -B slow.py     (serve.py must be running)
Each browser gets one processor thread, and a high-priority helper takes a fixed share of that thread in slices of a few milliseconds. `share` is what a second,
ordinary process on the same kind of thread got, measured in the same run. Rough guide, from memory of public scores and not measured here: one free thread of this PC
does about twice the work of a whole Raspberry Pi 4, so a share of .5 is about a Pi 4. Drawing is done by the processor unless `gpu`."""
import ctypes
import json
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

H = Path(__file__).resolve().parent
EDGE = next(p for p in (Path(r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'), Path(r'C:\Program Files\Microsoft\Edge\Application\msedge.exe')) if p.exists())
RUNS = [('full speed', None, 0, False), ('about a Pi 4', 2, .5, False), ('about half a Pi 4', 4, .75, False), ('about a quarter of a Pi 4', 6, .87, False), ('about a Pi 4, with this PC\'s graphics card', 8, .5, True)]
STEAL = """import sys, time
part = float(sys.argv[1]); slot = .016
while True:
    t = time.perf_counter()
    while time.perf_counter() - t < slot * part: pass
    time.sleep(slot * (1 - part))"""
COUNT = """import time
t = time.perf_counter(); n = 0
while time.perf_counter() - t < 4: n += 1
print(n)"""
k = ctypes.windll.kernel32
k.GetCurrentProcess.restype = ctypes.c_void_p
k.SetProcessAffinityMask.argtypes = [ctypes.c_void_p, ctypes.c_size_t]


def pin(mask):
    assert k.SetProcessAffinityMask(k.GetCurrentProcess(), mask)


if __name__ == '__main__':
    started, folders, shares = [], [], []
    try:
        for i, (name, thread, helpers, gpu) in enumerate(RUNS):
            d = tempfile.mkdtemp(prefix='hush-slow-')
            folders.append(d)
            if thread is not None:
                pin(1 << thread)                       # what is started now inherits it
            free = int(subprocess.run([sys.executable, '-c', COUNT], capture_output=True, text=True).stdout)
            if helpers:
                started.append(subprocess.Popen([sys.executable, '-c', STEAL, str(helpers)], creationflags=subprocess.HIGH_PRIORITY_CLASS))
            shares.append(round(int(subprocess.run([sys.executable, '-c', COUNT], capture_output=True, text=True).stdout) / free, 2))
            started.append(subprocess.Popen([str(EDGE), '--headless=new', f'--remote-debugging-port={9400 + i}', f'--user-data-dir={d}', '--no-first-run', '--window-size=1024,768', '--disable-extensions',
                                             *([] if gpu else ['--disable-gpu']), 'about:blank'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
            pin(0xFFFF)
        # every process of each browser must really be tied to its thread
        import time
        time.sleep(4)
        kids = subprocess.run(['powershell', '-NoProfile', '-Command', "Get-Process msedge | % { try { \"$($_.Id) $($_.ProcessorAffinity)\" } catch {} }; Get-CimInstance Win32_Process -Filter \"Name='msedge.exe'\" | ? CommandLine -match 'hush-slow' | % { \"OURS $($_.ProcessId)\" }"], capture_output=True, text=True).stdout.splitlines()
        aff = dict(x.split()[:2] for x in kids if x and x[0].isdigit() and len(x.split()) > 1)
        print('threads our browser processes may use:', sorted(aff.get(x.split()[1], '?') for x in kids if x.startswith('OURS')))
        with ThreadPoolExecutor(5) as p:
            out = list(p.map(lambda i: subprocess.run(['node', str(H / 'slow.mjs'), str(9400 + i)], capture_output=True, text=True, timeout=300), range(len(RUNS))))
        res = {}
        for (name, *_), share, o in zip(RUNS, shares, out):
            if o.returncode:
                print(name, 'FAILED', o.stderr[-300:])
                continue
            r = res[name] = json.loads(o.stdout)
            r['share'] = share
            print(f"{name}: share of the thread {share}, loaded in {r['load']:.0f} s, waits {r['held']}, skipped {r['skipped']}, plain sum {r['loop_ms']} ms")
            print('   ', ' | '.join(f"{x['ask']} {x['shown_per_s']}/s, speed {x['speed']}, longest {x['longest_ms']} ms, {x['over_100ms']} over .1 s" for x in r['parts']))
        (H / 'slow.json').write_text(json.dumps(res, indent=1))
    finally:
        for s in started:
            subprocess.run(['taskkill', '/PID', str(s.pid), '/T', '/F'], capture_output=True)
        for d in folders:
            shutil.rmtree(d, ignore_errors=True)
