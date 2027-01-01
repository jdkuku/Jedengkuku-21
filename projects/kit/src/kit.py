#!/usr/bin/env python3
"""kit.py: one command line for the whole film kit (Windows, macOS, Linux)

  python kit.py setup                       check Node, ffmpeg and Python libraries, install Playwright + Chromium
  python kit.py new <film> [--wide] [--style karton|bilog]
                                            start a film (9:16, or 16:9 with --wide). karton = flat cut-out people in the realistic world (default), bilog = the older round 3D heads
  python kit.py timing <film> [--voice F] [--script F] [--method auto|ctc|pauses|estimate]
                                            when is every word and letter spoken -> films/<film>/web/timing.json
  python kit.py dry <film>                  karton: runs every shot without pictures and lists the errors (seconds, not minutes)
  python kit.py stills <film> [0,45,90]     a few frames and one contact sheet (no frames given = middle of every shot)
  python kit.py cast <film> [--mode M]      the film's cast sheet (web/sheet.js), or the kit's people, poses, faces, hats
  python kit.py preview <film> 0-150        a small, quick MP4 of a part, with sound and captions
  python kit.py kinis <film>                karton: finds arms that jump in one frame and writes the in-betweens (web/kinis.json); run it when the acting is finished
  python kit.py render <film> [a-b]         all frames at full size; run it again to continue where it stopped
  python kit.py check <film> [a-b]          missing, black or frozen frames, one-frame flashes, jumps next to cuts
  python kit.py blur <film>                 karton: motion blur, shot by shot (out/blur); run it again to continue
  python kit.py light <film>                karton: lifts the dark shots so that they can be read on a phone (liwanag.txt, made from the frames)
  python kit.py mix <film>                  voice + sound effects + music (films/<film>/cues.py)
  python kit.py finish <film> [out.mp4]     captions + grade + sound + picture = the MP4, -14 LUFS
  python kit.py thumb <film> [frame]        thumbnail from web/thumb.js (or a film frame) + headline.py
  python kit.py poster <film> <kind>        karton: the big thumbnail, headline behind the heads (web/thumb.js + the film's own thumb.py; kinds: see that file)
  python kit.py all <film>                  (kinis,) render, check, (blur, light,) mix, finish

Options: -w WIDTH (picture width in pixels), -j JOBS (browsers at once), --query "&mode=look", --gpu, --fresh (render again)
Everything a command makes goes to films/<film>/out/."""
import argparse, json, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ENG, FILMS, WORLDS, SOUNDS, KARTON = ROOT / 'engine', ROOT / 'films', ROOT / 'worlds', ROOT / 'sounds', ROOT / 'karton'
KWORLDS = {'kalsada': [], 'abenida': ['abenida'], 'baybayin': ['baybayin']}  # worlds of the karton style; the older style has kalsada and bukid
ENV = {**os.environ, 'PYTHONUTF8': '1', 'PYTHONIOENCODING': 'utf-8'}
FPS = 30


def die(m): sys.exit('STOP: ' + m)
def run(cmd, env=None, **k): return subprocess.run([str(c) for c in cmd], env={**ENV, **(env or {})}, **k)


class Film:
    def __init__(self, name):
        self.dir = FILMS / name
        if not self.dir.is_dir(): die(f'there is no films/{name}. Films here: ' + ', '.join(sorted(p.name for p in FILMS.iterdir() if p.is_dir())))
        self.name = name; self.cfg = json.loads((self.dir / 'web/film.json').read_text('utf-8'))
        a, b = map(int, self.cfg.get('ratio', '9:16').split(':')); self.ar = a / b; self.wide = a > b
        self.out = self.dir / 'out'; self.out.mkdir(exist_ok=True); self.w = 1920 if self.wide else 1080
        self.frames = self.out / 'frames'; self.karton = self.cfg.get('style', 'bilog') == 'karton'; self.blur = self.out / 'blur'

    @property
    def tm(self):
        p = self.dir / 'web/timing.json'
        if not p.exists(): die(f'{p.relative_to(ROOT)} is missing: run  python kit.py timing {self.name}  first')
        return json.loads(p.read_text('utf-8'))

    @property
    def total(self): return round(self.tm['dur'] * FPS)

    def proj(self):  # which web/ folders are searched, first one wins
        L = [self.dir]; w = self.cfg.get('world', 'kalsada')
        if self.karton:
            if w not in KWORLDS: die(f'the karton style has the worlds {", ".join(KWORLDS)}; film.json asks for "{w}"')
            L += [WORLDS / x for x in KWORLDS[w]] + [ROOT / x for x in self.cfg.get('layers', [])] + [KARTON]
        elif w != 'kalsada': L.append(WORLDS / w)
        return os.pathsep.join(map(str, L))

    def query(self, extra=''): return f'&ar={self.ar:.6f}{self.cfg.get("query", "")}{extra or ""}'


def frames_of(s, total):
    if not s: return f'0-{total - 1}'
    if not re.fullmatch(r'\d+(-\d+)?(,\d+(-\d+)?)*', s): die('frames are written like 0-150 or 0,45,90')
    return s


def render(F, out, spec, w, jobs, extra='', gpu=False, fresh=False, quiet=False):
    F.tm; out = Path(out); out.mkdir(parents=True, exist_ok=True); L = []

    def one(j):
        log = out.parent / f'{out.name}.{j}.log'
        for _ in range(4):  # a browser that dies is started again and goes on where it stopped
            with open(log, 'w', encoding='utf-8') as h:
                r = run(['node', ENG / 'render.mjs', out, spec, w, 1, F.query(extra)], {'PROJ': F.proj(), 'JOB': f'{j}/{jobs}', **({} if fresh else {'RESUME': '1'}), **({'GPU': '1'} if gpu else {})}, stdout=h, stderr=subprocess.STDOUT)
            t = log.read_text('utf-8', 'replace')
            if r.returncode == 0: break
            if 'LOAD ERR' in t or 'Cannot find module' in t: break
        L.append(t); return r.returncode
    with ThreadPoolExecutor(jobs) as ex: rc = list(ex.map(one, range(jobs)))
    seen = []
    for t in L:
        for l in t.splitlines():
            if ('ERR' in l or 'rror' in l) and 'GL Driver' not in l and 'ReadPixels' not in l and l not in seen: seen.append(l)
    if seen: print('\n'.join(l[:600] for l in seen[:8]))
    if any('no phrase' in l for l in seen): print('-> a chapter file asks at(...) for words that are not in script.txt, or not after that second')
    if any(rc): die(f'a browser could not finish; see {out}.0.log')
    if not quiet:
        s = [float(m) for t in L for m in re.findall(r'([\d.]+) s/frame', t)]; print(f'{out}: ok, {sum(s) / max(1, len(s)) / jobs:.2f} s per frame with {jobs} browsers')
    return '\n'.join(L)


def info(F):  # cuts and length, asked from the film itself
    with tempfile.TemporaryDirectory() as t:
        L = render(F, Path(t) / 'p', '0', 90 if not F.wide else 160, 1, quiet=True, fresh=True)
    m = re.search(r'CUTS ([\d,]+)', L); return [int(x) for x in m[1].split(',')] if m else [0]


def cmd_setup(a):
    ok = True
    def have(n, why):
        nonlocal ok; p = shutil.which(n); print(('  ok   ' if p else '  NO   ') + n + ('' if p else ': ' + why)); ok &= bool(p); return p
    print('Programs'); have('node', 'install Node 18 or newer from https://nodejs.org'); have('ffmpeg', 'install ffmpeg (https://ffmpeg.org/download.html) with libass and libx264')
    print('Python libraries')
    for n, p in (('numpy', 'numpy'), ('PIL', 'pillow'), ('cv2', 'opencv-python-headless')):
        try: __import__(n); print('  ok   ' + p)
        except ImportError: print('  ..   installing ' + p); ok &= run([sys.executable, '-m', 'pip', 'install', p]).returncode == 0
    if shutil.which('node'):
        t = "const {createRequire}=require('module');const p=createRequire(process.argv[1])('playwright');p.chromium.launch({executablePath:process.env.KIT_CHROME||undefined}).then(b=>b.close()).then(()=>console.log('fine')).catch(e=>{console.log(e.message.split('\\n')[0]);process.exit(3)})"
        test = lambda: run(['node', '-e', t, ENG / 'render.mjs'], capture_output=True, text=True, cwd=ROOT)
        print('Browser'); r = test()
        if r.returncode:
            npm = shutil.which('npm') or 'npm'; npx = shutil.which('npx') or 'npx'
            if r.returncode != 3: run([npm, 'install', '--no-audit', '--no-fund'], cwd=ROOT)
            if test().returncode: run([npx, 'playwright', 'install', 'chromium'], cwd=ROOT)
            r = test()
        print('  ok   Playwright + Chromium' if r.returncode == 0 else '  NO   the browser does not start: ' + (r.stdout + r.stderr)[:400] + '\n       Is Chrome or Edge installed? Then set the environment variable KIT_CHROME to its program file and run setup again.'); ok &= r.returncode == 0
    if shutil.which('ffmpeg'):
        s = run(['ffmpeg', '-hide_banner', '-filters'], capture_output=True, text=True).stdout; print('  ok   captions (libass)' if ' subtitles ' in s else '  NO   this ffmpeg has no "subtitles" filter; take a full build'); ok &= ' subtitles ' in s
    print('\nReady. Try:  python kit.py preview template 0-120' if ok else '\nSomething is still missing, see NO above.'); sys.exit(0 if ok else 1)


def cmd_new(a):
    d = FILMS / a.film; kt = a.style == 'karton'
    if not re.fullmatch(r'[A-Za-z0-9_-]+', a.film): die('use letters, digits, - and _ for the name')
    if d.exists(): die(f'films/{a.film} exists already')
    shutil.copytree(FILMS / ('karton_template' if kt else 'template'), d, ignore=shutil.ignore_patterns('out', '__pycache__', 'timing.json', 'kinis.json')); B = ROOT / 'tools' / ('blank_karton' if kt else 'blank'); shutil.copy(B / 'k1.js', d / 'web/k1.js'); shutil.copy(B / 'cues.py', d / 'cues.py'); (d / 'web/thumb.js').unlink(missing_ok=True); (d / 'script.txt').write_text('', 'utf-8'); p = d / 'web/film.json'; c = json.loads(p.read_text('utf-8')); c['title'] = a.film
    if a.wide: c['ratio'] = '16:9'
    p.write_text(json.dumps(c, ensure_ascii=False, indent=2) + '\n', 'utf-8'); print(f'films/{a.film} is ready ({c["ratio"]}, {a.style}).\n1. put the exact words in films/{a.film}/script.txt and the voice in films/{a.film}/voice.mp3 (or .wav)\n2. python kit.py timing {a.film}\n3. write the shots in films/{a.film}/web/k1.js, look at them with  python kit.py stills {a.film}')


def voice_of(F):
    for n in ('voice.wav', 'voice.mp3', 'voice.m4a'):
        if (F.dir / n).exists(): return F.dir / n


def cmd_timing(a):
    F = Film(a.film); s = Path(a.script) if a.script else F.dir / 'script.txt'; v = Path(a.voice) if a.voice else voice_of(F)
    if s.exists() and not s.read_text('utf-8-sig').strip(): die(f'put the words of the film into {s.relative_to(ROOT)} first')
    if a.script and s.resolve() != (F.dir / 'script.txt').resolve(): shutil.copy(s, F.dir / 'script.txt'); s = F.dir / 'script.txt'
    if a.voice and v.parent.resolve() != F.dir.resolve(): shutil.copy(v, F.dir / ('voice' + v.suffix)); v = F.dir / ('voice' + v.suffix)
    c = [sys.executable, ROOT / 'tools/timing.py', s, F.dir / 'web/timing.json', '--method', a.method]
    if v: c += ['--voice', v]
    sys.exit(run(c).returncode)


def sheet(F, out, files, name, labels=None):
    p = F.out / name; run([sys.executable, ROOT / 'tools/sheet.py', p, *files, *(['--labels', ','.join(labels)] if labels else [])]); print('look at', p)


def spread(F, cuts): return [round(a + (b - a) * .55) for a, b in zip(cuts, cuts[1:] + [F.total])]


def cmd_stills(a):
    F = Film(a.film); spec = a.frames or ','.join(map(str, spread(F, info(F)))); spec = frames_of(spec, F.total); d = F.out / 'stills'; shutil.rmtree(d, ignore_errors=True)
    render(F, d, spec, a.w or (640 if F.wide else 432), a.j, a.query, a.gpu, True); fs = sorted(d.glob('f*.jpg')); [sheet(F, d, fs[i:i + 24], f'stills{i // 24 or ""}.jpg') for i in range(0, len(fs), 24)]


def cmd_cast(a):
    F = Film(a.film); d = F.out / 'cast'; shutil.rmtree(d, ignore_errors=True); q = f'&mode={a.mode or ("sheet" if (F.dir / "web/sheet.js").exists() and not F.cfg.get("query") else "people")}{a.query or ""}'
    L = render(F, d, '0', 90, 1, q, a.gpu, True, True); n = int(re.search(r'TOTAL (\d+)', L)[1]); render(F, d, f'0-{n - 1}', a.w or 360, a.j, q, a.gpu, True); m = re.findall(r'NAMES ([^\n]+)', L); sheet(F, d, sorted(d.glob('f*.jpg')), 'cast.jpg', m[0].strip().split(',') if m else None)


def cmd_render(a):
    F = Film(a.film); render(F, F.frames, frames_of(a.frames, F.total), a.w or F.w, a.j, a.query, a.gpu, a.fresh)


def cmd_check(a):
    F = Film(a.film); s = frames_of(a.frames, F.total).split('-'); sys.exit(run([sys.executable, ROOT / 'tools/check.py', F.frames, s[0], s[-1], '--cuts', ','.join(map(str, info(F))), '--sheet', F.out / 'check.jpg']).returncode)


def need_karton(F):
    if not F.karton: die('this command is for films of the karton style')


def cmd_dry(a):
    F = Film(a.film); need_karton(F)
    with tempfile.TemporaryDirectory() as t: L = render(F, Path(t) / 'p', '0', 64, 1, '&dry=1' + a.query, quiet=True, fresh=True)
    m = re.findall(r'(?:BAD|DRY) [^\n]+', L); print('\n'.join(x[:400] for x in m)); sys.exit(1 if any(x.startswith('BAD') for x in m) else 0)


def kinis(F, j=3, query=''):  # record every arm, find the jumps, write the in-betweens
    d = F.out / 'tala'; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True); K = F.dir / 'web/kinis.json'; n = 300; cuts = info(F)

    def one(a):
        L = render(F, d / f'p{a}', '0', 64, 1, f'&dry=1&tala=1&fa={a}&fb={min(a + n, F.total) - 1}{query}', quiet=True, fresh=True); (d / f'{a:05d}.txt').write_text('\n'.join(re.findall(r'TALA (\[.*\])', L)) + '\n', 'utf-8')
    with ThreadPoolExecutor(j) as ex: list(ex.map(one, range(0, F.total, n)))
    r = run([sys.executable, ROOT / 'tools/kinis.py', d, ','.join(map(str, cuts)), K, d / 'list.txt'])
    if r.returncode: die('the in-betweens could not be made')
    print('which arms, when:', d / 'list.txt')


def cmd_kinis(a): F = Film(a.film); need_karton(F); kinis(F, a.j, a.query)


def blur(F, rng='', fresh=False):
    r = run([sys.executable, ROOT / 'tools/blur.py', F.frames, F.blur, '--cuts', ','.join(map(str, info(F) + F.cfg.get('blur_cuts', []))), '--total', F.total, '--flash', ','.join(map(str, F.cfg.get('flash', []))), *(['--range', rng] if rng else []), *(['--fresh'] if fresh else [])])
    if r.returncode: die('motion blur stopped')


def cmd_blur(a): F = Film(a.film); blur(F, a.frames or '', a.fresh)
def light(F):
    if run([sys.executable, ROOT / 'tools/liwanag.py', F.frames, F.dir / 'liwanag.txt', '--cuts', ','.join(map(str, info(F))), '--total', F.total, *(['--lut', ENG / 'kulay.cube'] if F.karton else [])]).returncode: die('the brightness could not be measured')


def cmd_light(a): light(Film(a.film))


def mix(F, out):
    v = voice_of(F); d = F.tm['dur']; r = run([sys.executable, ENG / 'mix.py', v or '-', SOUNDS, SOUNDS / 'music', out, f'{d:.4f}'], {'PROJ': str(F.dir), 'PYTHONWARNINGS': 'ignore', **({'CHECK': '4'} if v else {'NOVO': '1'})})
    if r.returncode: die('the sound could not be mixed')


def cmd_mix(a): F = Film(a.film); mix(F, F.out / 'mix.wav'); print(F.out / 'mix.wav')


def finish(F, frames, wav, out, t0=0.0, t1=None, w=None, crf=19):
    t1 = t1 or F.tm['dur']; n = t1 - t0; w = w or F.w; w -= w % 2; h = round(w / F.ar / 2) * 2
    out = Path(out)
    if out.exists(): die(f'{out} exists already; give another name')
    with tempfile.TemporaryDirectory() as T:
        T = Path(T); r = run([sys.executable, ENG / ('captions_long.py' if F.wide else 'captions.py'), T / 'c.ass', f'{F.tm["dur"]:.4f}'], {'PROJ': str(F.dir)}, capture_output=True, text=True)
        if r.returncode: die('captions: ' + r.stderr[-600:])
        shutil.copy(ENG / 'web/LilitaOne.ttf', T); cut = f'atrim={t0}:{t1},asetpts=N/SR/TB,afade=t=out:st={max(0, n - .06):.3f}:d=0.06'
        r = run(['ffmpeg', '-hide_banner', '-nostats', '-i', wav, '-af', cut + ',ebur128', '-f', 'null', '-'], capture_output=True, text=True); I = re.findall(r'^\s*I:\s+(-?[\d.]+) LUFS', r.stderr, re.M)
        if not I: die('the loudness could not be measured')
        g = -14 - float(I[-1])
        af = f'{cut},volume={g:.2f}dB,aresample=192000,alimiter=limit=0.76:level=false:attack=1:release=50,aresample=48000'; vf = f"setpts=PTS+{t0}/TB,subtitles=c.ass:fontsdir=.,setpts=PTS-{t0}/TB,scale={w}:{h},format=yuv420p"
        if F.cfg.get('grade', F.karton): shutil.copy(ENG / 'kulay.cube', T); vf = 'lut3d=kulay.cube,vignette=PI/14,' + vf
        if (F.dir / 'liwanag.txt').exists() and (F.dir / 'liwanag.txt').read_text('utf-8').strip(): vf = (F.dir / 'liwanag.txt').read_text('utf-8').strip().replace('(n,', f'(n+{round(t0 * FPS)},') + ',' + vf
        r = run(['ffmpeg', '-v', 'error', '-framerate', FPS, '-start_number', round(t0 * FPS), '-i', Path(frames).resolve() / 'f%04d.jpg', '-i', Path(wav).resolve(), '-t', f'{n:.4f}', '-vf', vf, '-af', af, '-c:v', 'libx264', '-preset', 'medium', '-crf', crf, '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out.resolve()], cwd=T)
        if r.returncode: die('ffmpeg could not write the film')
    print('film:', out, f'({out.stat().st_size / 1e6:.1f} MB)')


def free(p):
    q, i = p, 2
    while q.exists(): q = p.with_name(f'{p.stem}_{i}{p.suffix}'); i += 1
    return q


def pics(F):  # the blurred pictures when all of them are there and not older than the frames
    if not F.blur.exists(): return F.frames
    old = [f for f in range(F.total) if not (F.blur / f'f{f:04d}.jpg').exists() or (F.blur / f'f{f:04d}.jpg').stat().st_mtime < (F.frames / f'f{f:04d}.jpg').stat().st_mtime]
    if old: die(f'{len(old)} blurred pictures are missing or older than their frame (first: {old[0]}); run  python kit.py blur {F.name} {old[0]}-{old[-1]} --fresh')
    print('with motion blur'); return F.blur


def cmd_finish(a):
    F = Film(a.film); m = [f for f in range(F.total) if not (F.frames / f'f{f:04d}.jpg').exists()]
    if m: die(f'{len(m)} frames are not rendered yet (first: {m[0]}); run  python kit.py render {F.name}')
    if not (F.out / 'mix.wav').exists(): mix(F, F.out / 'mix.wav')
    finish(F, pics(F), F.out / 'mix.wav', a.out or free(F.out / f'{F.name}.mp4'))


def cmd_preview(a):
    F = Film(a.film); s = frames_of(a.frames or f'0-{min(F.total, 240) - 1}', F.total)
    if not re.fullmatch(r'\d+-\d+', s): die('a preview needs one range, for example 0-150')
    x, y = map(int, s.split('-')); y = min(y, F.total - 1); d = F.out / 'preview'; shutil.rmtree(d, ignore_errors=True); w = a.w or (640 if F.wide else 432); render(F, d, f'{x}-{y}', w, a.j, a.query, a.gpu, True); mix(F, F.out / 'preview.wav'); finish(F, d, F.out / 'preview.wav', free(F.out / f'preview_{x}-{y}.mp4'), x / FPS, (y + 1) / FPS, w, 23)


def cmd_poster(a):  # three sets of stills: as it is, without people, people without shadows; their differences give the outline of the people
    F = Film(a.film); T = F.dir / 'thumb.py'; D = [F.out / f'poster{i}' for i in range(3)]
    if not T.exists(): die(f'films/{F.name} has no thumb.py; copy the one of films/torpedo or use  python kit.py thumb {F.name}')
    with tempfile.TemporaryDirectory() as t: n = int(re.search(r'TOTAL (\d+)', render(F, Path(t) / 'p', '0', 90, 1, '&mode=thumb', a.gpu, True, True))[1])
    for i, d in enumerate(D): render(F, d, f'0-{n - 1}', a.w or 2 * F.w, 1, '&mode=thumb' + (f'&wala={i}' if i else '') + (a.query or ''), a.gpu, a.fresh)
    o = free(F.out / f'{F.name}_poster_{a.kind}.jpg'); r = run([sys.executable, T, D[0], D[1], o, a.kind, D[2]]); print(o) if r.returncode == 0 else die('the poster could not be made')


def cmd_thumb(a):
    F = Film(a.film); d = F.out / 'thumb'; has = (F.dir / 'web/thumb.js').exists() and not a.from_film; f = a.frames or '0'; render(F, d, f, F.w, 1, '&mode=thumb' if has else '', a.gpu, True)
    for x in f.split(','):
        o = free(F.out / f'{F.name}_thumbnail_{x}.jpg'); r = run([sys.executable, ENG / 'thumb.py', d / f'f{int(x):04d}.jpg', o], {'PROJ': str(F.dir)}); print(o) if r.returncode == 0 else die('the headline could not be drawn')


def cmd_all(a):
    F = Film(a.film)
    if F.karton and not (F.dir / 'web/kinis.json').exists(): kinis(F, a.j)
    render(F, F.frames, f'0-{F.total - 1}', a.w or F.w, a.j, a.query, a.gpu, a.fresh); run([sys.executable, ROOT / 'tools/check.py', F.frames, '0', str(F.total - 1), '--cuts', ','.join(map(str, info(F))), '--sheet', F.out / 'check.jpg']); mix(F, F.out / 'mix.wav')
    if F.karton and F.cfg.get('blur', True): blur(F, '', a.fresh)
    if F.karton and not (F.dir / 'liwanag.txt').exists(): light(F)
    finish(F, pics(F), F.out / 'mix.wav', free(F.out / f'{F.name}.mp4'), w=a.w)


def main():
    P = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); S = P.add_subparsers(dest='cmd', required=True)
    for n in ('setup', 'new', 'timing', 'dry', 'stills', 'cast', 'preview', 'kinis', 'render', 'check', 'blur', 'light', 'mix', 'finish', 'thumb', 'poster', 'all'):
        p = S.add_parser(n)
        if n == 'setup': continue
        p.add_argument('film')
        if n in ('stills', 'preview', 'render', 'check', 'blur', 'thumb'): p.add_argument('frames', nargs='?')
        if n == 'finish': p.add_argument('out', nargs='?')
        if n == 'new': p.add_argument('--wide', action='store_true'); p.add_argument('--style', default='karton', choices=['karton', 'bilog'])
        if n == 'timing': p.add_argument('--voice'); p.add_argument('--script'); p.add_argument('--method', default='auto', choices=['auto', 'ctc', 'pauses', 'estimate'])
        if n == 'cast': p.add_argument('--mode', choices=['sheet', 'people', 'poses', 'faces', 'hats'], help='people, poses, faces, hats = reference pictures of the kit')
        if n == 'thumb': p.add_argument('--from-film', action='store_true', help='use a frame of the film itself')
        if n == 'poster': p.add_argument('kind')
        if n in ('dry', 'kinis', 'blur', 'stills', 'cast', 'preview', 'render', 'thumb', 'poster', 'all'):
            p.add_argument('-w', type=int); p.add_argument('-j', type=int, default=max(1, min(4, os.cpu_count() or 2))); p.add_argument('--query', default=''); p.add_argument('--gpu', action='store_true'); p.add_argument('--fresh', action='store_true')
    a = P.parse_args(); globals()['cmd_' + a.cmd](a)


if __name__ == '__main__': main()
