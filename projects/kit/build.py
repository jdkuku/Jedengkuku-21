#!/usr/bin/env python3
"""build.py <empty out dir> [--sounds <dir with game-sound-effects, media-cut-workbench-sounds-sfx> --music <wagon-wheels.ogg>] [--timing <kariton timing.json>] [--examples <dir>]
Puts the downloadable kit together: src/ + the engine modules of the films in this repository, flattened into one engine/web."""
import argparse, glob, json, os, re, shutil, subprocess, sys
from pathlib import Path
K = Path(__file__).resolve().parent; PJ = K.parent; P = argparse.ArgumentParser(); P.add_argument('out'); P.add_argument('--sounds'); P.add_argument('--music'); P.add_argument('--timing'); P.add_argument('--examples'); a = P.parse_args(); O = Path(a.out).resolve()
if O.exists() and any(O.iterdir()): sys.exit(f'{O} is not empty')
shutil.copytree(K / 'src', O, dirs_exist_ok=True, ignore=shutil.ignore_patterns('out', '__pycache__', 'node_modules', 'model'))
def mods(chain, *start): return dict(l.split('\t') for l in subprocess.run(['node', K / 'kitlib.mjs', chain, *start], cwd=PJ, capture_output=True, text=True, check=True).stdout.splitlines())
def cp(s, d): d.parent.mkdir(parents=True, exist_ok=True); shutil.copy(s, d)
E = O / 'engine/web'; own = {'main.js', 'story.js'}; film = {'k1.js', 'k2.js', 'k3.js', 'sheet.js', 'thumb.js', 'look.js'}
for u, p in mods('kariton:kotse:yero:palayok:tubo:bote', 'index.html', 'main.js', *film).items():
    if u in own: continue
    cp(PJ / p, (O / 'films/kariton/web' if u in film else E) / u)
have = {str(p.relative_to(E)) for p in E.rglob('*') if p.is_file()}
for u, p in mods('kotse:yero:palayok:tubo:bote', 'bukid.js', 'car.js', 'kites.js', 'puno.js').items():  # the open field of the Kotse film is a second world: only what differs from the street
    if u not in have or (PJ / p).read_bytes() != (E / u).read_bytes(): cp(PJ / p, O / 'worlds/bukid/web' / u)
for n in ('captions.py', 'mix.py', 'thumb.py', 'render.mjs'): cp(PJ / 'bote' / n, O / 'engine' / n)
cp(PJ / 'kotse/captions_long.py', O / 'engine/captions_long.py')
cp(K / 'OFL.txt', O / 'engine/web/LilitaOne-OFL.txt'); cp(K / 'three-LICENSE.txt', O / 'engine/web/lib/LICENSE-three.txt')
for n in ('script.txt', 'cues.py', 'headline.py'): cp(PJ / 'kariton' / n, O / 'films/kariton' / n)
def sub(f, *R):
    s = f.read_text('utf-8')
    for x, y in R:
        if s.count(x) != 1: sys.exit(f'{f.name}: expected once: {x[:70]}')
        s = s.replace(x, y)
    f.write_text(s, 'utf-8')
sub(O / 'engine/render.mjs', ("(process.env.PROJ || '').split(':')", "(process.env.PROJ || '').split(path.delimiter)"), ("chromium.launch({ args:", "chromium.launch({ executablePath: process.env.KIT_CHROME || undefined, /* KIT_CHROME = path of an installed Chrome or Edge, when Playwright's own browser cannot be downloaded */ args:"), ('PROJ=<project dir>[:<second dir>]', 'PROJ=<film dir>[:<world dir>] (; between them on Windows)'))
sub(O / 'engine/captions_long.py', ("D = os.path.dirname(os.path.abspath(__file__));", "D = os.environ.get('PROJ') or os.path.dirname(os.path.abspath(__file__));"))
sub(O / 'engine/mix.py', ("glob.glob(f'{SFX}/media-cut-workbench-sounds-sfx/**/{n[2:]}-*.wav', recursive=True)", "glob.glob(f'{SFX}/media-cut-workbench-sounds-sfx/**/{n[2:]}-*.*', recursive=True)"), ("media-cut-workbench-sounds-sfx/**/001-*.wav (both CC0)", "media-cut-workbench-sounds-sfx/001-*.ogg (both CC0)"),
    ("W = [] if os.environ.get('NOVO') else json.load(open((os.environ.get('PROJ') or HERE) + '/web/timing.json'))['words']", "W = json.load(open((os.environ.get('PROJ') or HERE) + '/web/timing.json', encoding='utf-8'))['words']"),
    ("def w(x, frm=0): return next(k['s'] for k in W if nz(k['w']) == nz(x) and k['s'] >= frm - .01)", "def w(x, frm=0):\n    r = next((k['s'] for k in W if nz(k['w']) == nz(x) and k['s'] >= frm - .01), None)\n    if r is None: sys.exit(f'cues.py: the word \"{x}\" is not spoken after {frm} s (one single word, spelled as in script.txt)')\n    return r"),
    ("[(round(i / 2, 1), round(float(d[i]), 1),", "[(round(float(i) / 2, 1), round(float(d[i]), 1),"),
    ("exec(compile(open(PROJ + '/cues.py').read(), 'cues.py', 'exec'))", "exec(compile(open(PROJ + '/cues.py', encoding='utf-8').read(), PROJ + '/cues.py', 'exec'))"))
for n in ('template', 'bukid_16x9'): subprocess.run([sys.executable, O / 'tools/timing.py', O / 'films' / n / 'script.txt', O / 'films' / n / 'web/timing.json', '--method', 'estimate'], check=True, stdout=subprocess.DEVNULL)
if a.timing: cp(a.timing, O / 'films/kariton/web/timing.json')
if a.sounds:
    S = O / 'sounds'; G = S / 'game-sound-effects'; Mw = S / 'media-cut-workbench-sounds-sfx'; Mw.mkdir(parents=True); L = ['# Sounds in this kit', '', 'Use the name in `cues.py`: `g:` + the name, or `m:` + the number. All of them are CC0 (free for any use); see LICENSES.md.', '']
    src = Path(a.sounds) / 'game-sound-effects/package'; cp(src / 'LICENSE', G / 'LICENSE')
    for d in sorted((src / 'public/sounds').iterdir()):
        n = sorted(p.stem for p in d.glob('*.mp3'))
        for p in d.glob('*.mp3'): cp(p, G / d.name / p.name)
        if n: L += [f'## g: {d.name} ({len(n)})', '', ' '.join(f'`{x}`' for x in n), '']
    src = Path(a.sounds) / 'media-cut-workbench-sounds-sfx/package'; cp(src / 'licenses/sound-cc0-LICENSE.txt', Mw / 'LICENSE-CC0.txt'); W = sorted((src / 'audio').glob('*.wav')); L += [f'## m: media-cut-workbench ({len(W)})', '', ' '.join(f'`{p.stem.split("-")[0]}` {p.stem.split("-", 1)[1]} ·' for p in W), '']
    from concurrent.futures import ThreadPoolExecutor
    list(ThreadPoolExecutor(4).map(lambda p: subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-c:a', 'libvorbis', '-q:a', '6', '-map_metadata', '-1', Mw / (p.stem + '.ogg')], check=True), W)); (S / 'SOUNDS.md').write_text('\n'.join(L), 'utf-8')
if a.music: cp(a.music, O / 'sounds/music/wagon-wheels.ogg')
if a.examples: shutil.copytree(a.examples, O / 'examples', dirs_exist_ok=True)
n = [p for p in O.rglob('*') if p.is_file()]; print(len(n), 'files', round(sum(p.stat().st_size for p in n) / 1e6, 1), 'MB in', O)
