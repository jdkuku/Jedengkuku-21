#!/usr/bin/env python3
"""build.py <empty out dir> [--sounds <dir with game-sound-effects, media-cut-workbench-sounds-sfx> --music <dir with the music>] [--timing <film>=<timing.json>]... [--lut <grade.cube>] [--examples <dir>]
Puts the downloadable kit together: src/ + the engine modules of the films in this repository, flattened into one engine/web."""
import argparse, glob, json, os, re, shutil, subprocess, sys
from pathlib import Path
K = Path(__file__).resolve().parent; PJ = K.parent; P = argparse.ArgumentParser(); P.add_argument('out'); P.add_argument('--sounds'); P.add_argument('--music'); P.add_argument('--timing', action='append', default=[], help='<film>=<timing.json>, as often as needed'); P.add_argument('--examples'); P.add_argument('--lut', help='grade made by karton/kulay.py'); a = P.parse_args(); O = Path(a.out).resolve()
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
# ---------- the karton style: flat people in the realistic world ----------
KT = O / 'karton/web'; eng = {str(p.relative_to(E)) for p in E.rglob('*') if p.is_file()} | {'timing.json'}; mine = lambda d: {p.name for p in (K / 'src' / d).glob('*') if p.is_file()}
def layer(chain, dest, skip, *start):  # everything these files use that is not in the kit yet
    for u, p in mods(chain, *start).items():
        if u in skip or (O / dest / u).exists() or 'lib/' in u: continue
        if (E / u).exists() and (PJ / p).read_bytes() == (E / u).read_bytes(): continue
        cp(PJ / p, O / dest / u)
base = 'kariton:kotse:yero:palayok:tubo:bote'; kt = {'kt_mesh.js', 'kt_dala.js', 'kt_poste.js'}
layer('karton:' + base, 'karton/web', {'main.js', 'story.js', 'bukid.js', 'kalye.js'}, 'gfx.js', 'light.js', 'kt_tunay.js', 'kt_cast.js', 'kt_pisika.js', 'kt_lakad.js', 'kt_likod.js', 'kt_dyip.js', *kt)
for n, d in (('gamit5.js', 'init'), ('fx6.js', 'torpedo'), ('awto.js', 'torpedo'), ('bigkas.js', 'walnut'), ('bilis.js', 'walnut')): cp(PJ / d / 'web' / n, KT / n)
shutil.copytree(PJ / 'karton/web/tunay', KT / 'tunay')
have = lambda d: {p.name for p in (O / d).glob('*')}
FILM = {'heat_purge': 'init', 'torpedo': 'torpedo', 'walnut': 'walnut'}
layer('init:karton:' + base, 'worlds/abenida/web', have('karton/web') - {'awto.js'} | {'main.js', 'story.js'}, 'kalsada.js', 'awto.js', 'tauhan2.js', 'dagdag.js', 'bukid.js')
T_ = {'main.js', 'story.js', 'sheet.js', 'thumb.js', 'b1.js', 'b2.js', 'b3.js', 'b4.js'}
layer('torpedo:init:karton:' + base, 'worlds/baybayin/web', have('karton/web') - {'kt_tunay.js'} | T_, 'stage.js', 'kt_tunay.js', 'tauhan3.js', 'b1.js', 'b2.js', 'b3.js', 'b4.js')
for n in ('mundo2.js', 'tanaw.js', 'tauhan4.js', 'lahat.js'): cp(PJ / 'walnut/web' / n, O / 'worlds/baybayin/web' / n)
# rowing, ladder, lantern and the guard stand in a chapter of the Torpedo film: new films get them without its shots
L, on = ['// rowing in two boats, climbing the ladder, the lantern, the guard on his stool (taken out of films/torpedo/web/b3.js by build.py)'], True
for l in (PJ / 'torpedo/web/b3.js').read_text('utf-8').splitlines()[1:]:
    if l.startswith('import'): L.append(l.replace("import { at } from './stage.js'; ", '')); continue
    if re.match(r'export const W\b|const HZ|const s\d+|const bawi', l): on = False; continue
    if re.match(r'(/\*\*.*?\*/ )?(export )?const|/\*\* boat|/\*\* |const ', l): on = True
    if on and not l.startswith('// ') and l.strip(): L.append(l)
(O / 'worlds/baybayin/web/tropa.js').write_text('\n'.join(L) + '\n', 'utf-8')
for f, d in FILM.items():
    for p in (PJ / d / 'web').glob('*.js'):
        if re.fullmatch(r'b\d|k\d+|sheet|thumb|stage' if f == 'walnut' else r'b\d|sheet|thumb', p.stem): cp(p, O / 'films' / f / 'web' / p.name)
    for n in ('script.txt', 'cues.py', 'thumb.py', 'captions_y.json', 'liwanag.txt'):
        if (PJ / d / n).exists(): cp(PJ / d / n, O / 'films' / f / n)
for n in ('luma.json', 'kinis.json', 'lahat.js'): cp(PJ / 'walnut/web' / n, O / 'films/walnut/web' / n)
if a.lut: cp(a.lut, O / 'engine/kulay.cube')
MUSIC = ('tailwind', 'fearless-sailors', 'lost-city')
def sub(f, *R):
    s = f.read_text('utf-8')
    for x, y in R:
        if s.count(x) != 1: sys.exit(f'{f.name}: expected once: {x[:70]}')
        s = s.replace(x, y)
    f.write_text(s, 'utf-8')
sub(O / 'engine/render.mjs', ("(process.env.PROJ || '').split(':')", "(process.env.PROJ || '').split(path.delimiter)"), ("chromium.launch({ args:", "chromium.launch({ executablePath: process.env.KIT_CHROME || undefined, /* KIT_CHROME = path of an installed Chrome or Edge, when Playwright's own browser cannot be downloaded */ args:"), ('PROJ=<project dir>[:<second dir>]', 'PROJ=<film dir>[:<world dir>] (; between them on Windows)'))
sub(O / 'engine/captions_long.py', ("D = os.path.dirname(os.path.abspath(__file__));", "import salita; D = os.environ.get('PROJ') or os.path.dirname(os.path.abspath(__file__));"), ("json.load(open(D + '/web/timing.json'))['words']", "salita.load(D + '/web/timing.json')"),
    ("P = {", "P = {'ilang', 'walong', 'ilalim', 'gilid', 'pagitan', 'maliit', 'noong', 'taong', 'halos', 'buong', 'agad', 'biglang', 'bakanteng', 'hanggang', 'sariling', 'mahinang', 'malaking', 'napakalaking', 'mataas', 'madilim', 'pinaka-hindi', 'uss', 'commander', 'gato-class', 'scuttling', 'water', 'supply', 'enemy', 'mail', "), ("com(y['w']) else '')", "com(y['w']) and cl(y['w'])[-1] not in ':\u2014' else '')"))
sub(O / 'engine/captions.py', ("json.load(open(W+'/web/timing.json'))['words']", "__import__('salita').load(W+'/web/timing.json')"))
for f in ('heat_purge', 'torpedo'): sub(O / 'films' / f / 'thumb.py', *([("HERE + '/../bote/web/LilitaOne.ttf'", "HERE + '/../../engine/web/LilitaOne.ttf'")] if f == 'heat_purge' else [("'/../init/thumb.py').read()", "'/../heat_purge/thumb.py', encoding='utf-8').read()")]))
sub(O / 'engine/mix.py', ("glob.glob(f'{SFX}/media-cut-workbench-sounds-sfx/**/{n[2:]}-*.wav', recursive=True)", "glob.glob(f'{SFX}/media-cut-workbench-sounds-sfx/**/{n[2:]}-*.*', recursive=True)"), ("media-cut-workbench-sounds-sfx/**/001-*.wav (both CC0)", "media-cut-workbench-sounds-sfx/001-*.ogg (both CC0)"),
    ("W = [] if os.environ.get('NOVO') else json.load(open((os.environ.get('PROJ') or HERE) + '/web/timing.json'))['words']", "W = json.load(open((os.environ.get('PROJ') or HERE) + '/web/timing.json', encoding='utf-8'))['words']"),
    ("def w(x, frm=0): return next(k['s'] for k in W if nz(k['w']) == nz(x) and k['s'] >= frm - .01)", "def w(x, frm=0):\n    r = next((k['s'] for k in W if nz(k['w']) == nz(x) and k['s'] >= frm - .01), None)\n    if r is None: sys.exit(f'cues.py: the word \"{x}\" is not spoken after {frm} s (one single word, spelled as in script.txt)')\n    return r"),
    ("[(round(i / 2, 1), round(float(d[i]), 1),", "[(round(float(i) / 2, 1), round(float(d[i]), 1),"),
    ("exec(compile(open(PROJ + '/cues.py').read(), 'cues.py', 'exec'))", "exec(compile(open(PROJ + '/cues.py', encoding='utf-8').read(), PROJ + '/cues.py', 'exec'))"))
sub(O / 'worlds/baybayin/web/lahat.js', ("from './b3.js'", "from './tropa.js'"), ('export { sa, env, say, TM, habi, prop }', 'export { at, at as sa, env, say, TM, prop }'))
sub(KT / 'bilis.js', ("import { HUKAY } from './bukid.js';", "import * as LUPA from './bukid.js'; const HUKAY = LUPA.HUKAY || { value: { z: 1 } } /* only the coast has ground with a hole in it */;"))
for n in ('template', 'bukid_16x9', 'karton_template'): subprocess.run([sys.executable, O / 'tools/timing.py', O / 'films' / n / 'script.txt', O / 'films' / n / 'web/timing.json', '--method', 'estimate'], check=True, stdout=subprocess.DEVNULL)
for x in a.timing: n, p = x.split('=', 1); cp(p, O / 'films' / n / 'web/timing.json')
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
if a.music:  # the whole Wagon Wheels; of the longer pieces a smaller copy with the part the example Shorts need
    (O / 'sounds/music').mkdir(parents=True, exist_ok=True); cp(Path(a.music) / 'wagon-wheels.ogg', O / 'sounds/music/wagon-wheels.ogg')
    for n in MUSIC: subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', Path(a.music) / (n + '.ogg'), '-c:a', 'libvorbis', '-q:a', '1', '-ac', '2', O / 'sounds/music' / (n + '.ogg')], check=True)
q = O / 'karton/web/kt_pisika.js'; q.write_text(q.read_text('utf-8').replace('The reference is the channel in PAG-AARAL.md: its public moving previews, eight pictures a second, read picture by picture. What they show:', 'The numbers were measured in moving cartoons of this kind:'), 'utf-8')
if a.examples: shutil.copytree(a.examples, O / 'examples', dirs_exist_ok=True); subprocess.run([sys.executable, K / 'basahin.py', O / 'README.md', O / 'examples', O / 'BASAHIN.html'], check=True)
n = [p for p in O.rglob('*') if p.is_file()]; print(len(n), 'files', round(sum(p.stat().st_size for p in n) / 1e6, 1), 'MB in', O)
