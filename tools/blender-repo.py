"""The local-only repo for Blender files, the handoff and working files that do not go public. It has no GitHub address and refuses to push.
Its history is in .git-blender beside the normal .git, which ignores that folder, Blender files and the handoff.
Files that Smoke Signal tracks and files it ignores for safety, such as tokens, are refused.

python -B tools/blender-repo.py status                    what changed since the last save
python -B tools/blender-repo.py save "note" [FILE ...]    save every change; name new files to start tracking them (@LIST reads names from a file)
python -B tools/blender-repo.py log [FILE]                earlier saves
python -B tools/blender-repo.py copy SAVE FILE NEW_FILE   write an earlier version to a new file; the current one is untouched
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORE = ROOT / '.git-blender'
ALLOWED = re.compile(r'\.blend$|(^|/)HANDOFF[^/]*\.md$')


def git(*args, **kw):
    return subprocess.run(['git', f'--git-dir={STORE}', f'--work-tree={ROOT}', *args], cwd=ROOT, check=True, **kw)


def lines(*args):
    return [x for x in git(*args, capture_output=True, text=True, encoding='utf8').stdout.split('\0') if x]


def inside(name):
    path = Path(name).resolve()
    if not path.is_relative_to(ROOT):
        sys.exit(f'Outside the project: {name}')
    return path.relative_to(ROOT).as_posix()


def create():
    subprocess.run(['git', 'init', '--quiet', '--bare', str(STORE)], check=True)
    # Blender files are already compressed: store them whole, without slow attempts to shrink them.
    for key, value in (('core.bare', 'false'), ('core.autocrlf', 'false'), ('core.bigFileThreshold', '1m'), ('core.compression', '0'), ('gc.auto', '0')):
        git('config', key, value)
    (STORE / 'info/attributes').write_text('* -text\n')      # keep every byte, line endings included
    (STORE / 'hooks').mkdir(exist_ok=True)
    (STORE / 'hooks/pre-push').write_text('#!/bin/sh\necho "The Blender repo is local only." >&2\nexit 1\n', newline='\n')


def save(note, names):
    if not STORE.exists():
        create()
    names = [x for n in names for x in (Path(n[1:]).read_text(encoding='utf8').splitlines() if n.startswith('@') else [n])]
    names = [inside(ROOT / n if (ROOT / n).exists() else n) for n in names]
    missing = [n for n in names if not (ROOT / n).is_file()]
    if missing:
        sys.exit(f'Not a file: {missing[:5]}')
    free = set(subprocess.run(['git', 'ls-files', '-z', '--others', '--exclude-standard'], cwd=ROOT, check=True, capture_output=True).stdout.decode().split('\0'))
    bad = [n for n in names if n not in free and not ALLOWED.search(n)]
    if bad:
        sys.exit(f'Tracked or ignored by Smoke Signal: {bad[:5]}')
    gone = lines('ls-files', '--deleted', '-z')
    if gone:
        print('Missing from disk, kept in earlier saves:', *gone, sep='\n  ')
    git('add', '--update', '--', '.')
    if names:
        git('update-index', '--add', '-z', '--stdin', input='\0'.join(names).encode())
    if not lines('diff', '--cached', '--name-only', '-z'):
        return print('Nothing changed since the last save.')
    git('commit', '--quiet', '-m', note)
    git('--no-pager', 'log', '-1', '--shortstat', '--format=Saved %h  %s')


def main(what='', *rest):
    if what == 'save' and rest and rest[0].strip():
        return save(rest[0], rest[1:])
    if what in ('status', 'log', 'copy') and not STORE.exists():
        sys.exit('No Blender repo here yet; the first save creates it.')
    if what == 'status' and not rest:
        return git('status', '--short', '--untracked-files=no')
    if what == 'log' and len(rest) < 2:
        return git('--no-pager', 'log', '--date=short', '--format=%h  %ad  %s', '--', *map(inside, rest))
    if what == 'copy' and len(rest) == 3:
        new = Path(rest[2])
        if new.exists():
            sys.exit(f'Already exists: {new}')
        data = git('cat-file', 'blob', f'{rest[0]}:{inside(rest[1])}', capture_output=True).stdout
        new.write_bytes(data)
        return print('Wrote', new)
    sys.exit(__doc__)


if __name__ == '__main__':
    main(*sys.argv[1:])
