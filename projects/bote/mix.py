#!/usr/bin/env python3
"""mix.py <voice.wav> <sfx dir> <music dir> <out.wav> [seconds]
Voice + recorded music beds + recorded sound effects, every effect aligned to its picture event.
Effects: 'g:name' = game-sound-effects/**/name.mp3, 'm:001' = media-cut-workbench-sounds-sfx/**/001-*.wav (both CC0).
Levels are dB relative to the voice's own speech level. Nothing here is synthesized."""
import sys, glob, json, subprocess, os, re, numpy as np
from concurrent.futures import ThreadPoolExecutor
VO, SFX, MUS, OUT = sys.argv[1:5]; D = float(sys.argv[5]) if len(sys.argv) > 5 else 109.0; SR = 48000; N = int(D * SR); HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(HERE + '/web/timing.json'))['words']; nz = lambda s: re.sub(r"[^a-z']", '', s.lower())
def w(x, frm=0): return next(k['s'] for k in W if nz(k['w']) == nz(x) and k['s'] >= frm - .01)
def load(p, ch=2, af='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-af', af, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).astype(np.float64)
db = lambda x: 10 ** (x / 20)
def loud(a, win=.05):  # loudest short window
    m = (a ** 2).mean(1); k = int(win * SR); c = np.cumsum(np.concatenate([[0], m])); return np.sqrt(((c[k:] - c[:-k]) / k).max()) if len(m) > k else np.sqrt(m.mean())
vo = load(VO)[:N]; vo = np.pad(vo, ((0, N - len(vo)), (0, 0))); fr = np.sqrt((vo[:N // 960 * 960].reshape(-1, 960, 2) ** 2).mean((1, 2))); act = fr > fr.max() * .08; VR = np.sqrt((fr[act] ** 2).mean())
C = []  # (time, sound, level dB, {options}); align: 'on' attack on the event, 'pk' loudest moment on the event
def s(t, n, g=-11, al='on', sp=1.0, cut=None, pan=0.0, fade=.05): C.append((t, n, g, al, sp, cut, pan, fade))
# --- opening
s(.05, 'g:creak1', -10); s(.02, 'g:rooster-2', -15, cut=1.6, fade=.4); s(w('nagulat'), 'g:gasp-1', -9); s(w('nagulat'), 'm:088', -13); s(w('bote') + .02, 'g:drip-2', -8); s(w('bote') + .10, 'm:170', -14)
s(w('pinto') + .1, 'g:creak2', -13); s(w('nakatali'), 'g:handleSmallLeather', -9); s(w('makapal'), 'm:020', -10); s(w('pisi'), 'm:095', -13); s(w('pisi') + .35, 'm:096', -15)
for i in range(4): s(w('agad') + .12 + i * .24, f'g:footstep0{i + 1}', -13)
s(w('humalakhak') + .05, 'g:laugh-1', -11, cut=1.7, fade=.4); s(w('labas') + .2, 'g:chicken-1', -16); s(w('hoy') - .02, 'm:098', -11); s(w('nagpapainom') + .45, 'g:water_flow-1', -13, cut=1.4, fade=.3); s(w('malunod'), 'g:bubbles-1', -11, cut=1.0); s(w('mo', 19), 'g:laugh-2', -13, cut=1.1, fade=.3)
# --- "hintayin mo lang"
s(19.98, 'g:doorOpen_1', -9); s(w('mas', 21), 'm:087', -12); s(w('masipag'), 'm:041', -14); s(w('masipag') + .45, 'g:squish-1', -15); s(w('masipag') + .95, 'g:squish-2', -15); s(w('magsara'), 'm:048', -12); s(w('magsara') + .1, 'g:gasp-3', -13); s(w('ngumiti') + .32, 'm:036', -15)
# --- making it
for i, t in enumerate((28.62, 29.02, 29.42, 29.82)): s(t, f'g:hammer-{i % 5 + 1}', -7)
s(w('nagkabit'), 'g:metalClick', -10); s(w('maliit') + .1, 'm:102', -15, cut=.9); s(w('eye-hook') + .25, 'g:wrench-1', -11, cut=1.0); s(w('hamba') + .2, 'm:029', -10); s(w('pinadaan') + .05, 'g:cloth1', -8); s(w('pinadaan') + .45, 'g:cloth3', -9); s(w('matibay'), 'g:creak3', -11); s(w('matibay') + .5, 'g:laugh-2', -16, cut=.8); s(w('itinali'), 'g:clothBelt', -8); s(w('dulo', 37), 'g:handleSmallLeather2', -7); s(w('pinto', 38), 'm:030', -11)
s(w('bote', 40.3), 'g:pour-1', -9, cut=1.0, fade=.15); s(w('bote', 40.3) + .45, 'm:160', -13, cut=.9); s(w('tubig', 41.3) + .12, 'g:wrench-2', -13, cut=.35); s(w('tubig', 41.3) + .42, 'm:052', -9)
# --- arms full
for i in range(9): s(42.35 + i * .40, f'g:footstep0{i % 8}', -14)
s(w('dumaan') + .2, 'g:chicken-2', -13, cut=1.2); s(w('maraming') + .1, 'g:chicken-4', -12, cut=1.0); s(47.40, 'm:021', -4); s(47.42, 'g:impactWood_heavy_001', -4); s(47.55, 'g:doorOpen_2', -7); s(47.62, 'g:chicken-3', -10, cut=1.1); s(w('nanlaki'), 'g:gasp-2', -8); s(w('nanlaki') + .02, 'm:019', -9)
s(50.75, 'g:creak1', -9, sp=.80); s(51.75, 'g:creak2', -10, sp=.85); s(52.75, 'g:creak3', -11, sp=.85); s(53.84, 'm:065', -5); s(53.98, 'm:097', -13)
# --- the secret
s(w('ang', 54.3) + .30, 'g:chain-1', -13, cut=.7); s(w('sikreto') + .1, 'm:143', -14); s(w('gravity', 55), 'g:ground_slam-1', -6); s(w('counterweight'), 'g:ground_slam-2', -5); s(w('counterweight') + .1, 'g:tambourine-2', -14); s(w('binubuksan'), 'g:doorOpen_1', -9); s(58.6, 'g:creak1', -12); s(60.0, 'm:091', -14, cut=1.2); s(w('pataas'), 'm:049', -11)
s(w('mabigat') + .1, 'g:creak2', -11, sp=.7); s(w('bitawan'), 'm:051', -8); s(w('bitawan') + .05, 'm:093', -13, cut=1.1); s(w('hinihila', 64), 'm:020', -9); s(w('gravity', 64), 'm:026', -10); s(w('pababa'), 'm:094', -13, cut=.9); s(w('kusa', 67), 'm:050', -12); s(67.8, 'g:creak3', -12, sp=.8); s(69.35, 'm:065', -6); s(69.45, 'g:clap-1', -13)
s(w('spring') + .12, 'm:045', -10); s(w('spring') + .45, 'm:090', -9); s(w('door', 71) + .15, 'm:047', -9); s(w('closer'), 'm:102', -13, cut=.8)
# --- why so soft?
s(w('teka'), 'm:098', -11); s(74.0, 'g:creak2', -11, sp=.85); s(75.62, 'm:064', -6); s(w('bumalabag') + .15, 'm:096', -14); s(w('tubig', 77.9) - .10, 'm:051', -10); s(w('tubig', 77.9), 'm:042', -16); s(79.0, 'g:pour-2', -9, cut=1.15, fade=.2); s(w('dagdagan') + .02, 'g:squish-3', -10); s(80.22, 'g:doorOpen_2', -11); s(81.05, 'g:doorClose_4', 0); s(81.05, 'g:impactWood_heavy_000', -1); s(81.06, 'g:ground_slam-3', -6); s(81.45, 'm:099', -7); s(81.62, 'g:bird-1', -15, cut=.9, fade=.3)
# --- the storm at Jomar's
s(82.35, 'g:wind-1', -12, cut=7.2, fade=.8); s(88.8, 'g:wind-3', -17, cut=7.4, fade=.6); s(82.5, 'g:owl-1', -15, cut=1.3); s(84.35, 'g:chicken-3', -11, cut=1.3); s(83.6, 'g:leaves-1', -14); s(86.25, 'g:creak1', -10)
for i, (t, g) in enumerate(((87.42, 1), (88.18, 2), (89.95, -6), (90.72, -7), (91.50, -7), (92.60, -11), (93.55, -12), (94.60, -14), (95.50, -14))): s(t, f'g:doorClose_{i % 4 + 1}', g); s(t, f'g:impactWood_heavy_00{i % 5}', g - 1); s(t + .01, f'g:ground_slam-{i % 5 + 1}', g - 6)
s(88.75, 'g:creak2', -13); s(90.05, 'g:gasp-1', -12); s(92.15, 'g:bee-1', -13, sp=1.7, cut=2.2, fade=.3, pan=-.5); s(92.9, 'g:bee-2', -12, sp=1.8, cut=2.8, fade=.4, pan=.5); s(94.5, 'g:bee-3', -12, sp=1.8, cut=1.6, fade=.3); s(95.25, 'm:048', -14)
# --- the quiet house
s(96.4, 'g:crickets-1', -17, cut=9.6, fade=.8); s(97.78, 'g:doorOpen_1', -13); s(98.50, 'g:drink-1', -7, cut=.9); s(99.55, 'g:porcelain-2', -13); s(101.15, 'g:drink-3', -14, cut=.8); s(102.35, 'g:snore-1', -12, cut=1.5, fade=.3); s(w('nakasilip') - .1, 'g:leaves-2', -14); s(w('jomar', 104.8), 'm:096', -14); s(104.3, 'g:bee-2', -18, sp=1.8, cut=1.8, fade=.4); s(w('bintana'), 'g:gasp-3', -12)
# --- everyone has one
s(106.7, 'g:crowd-1', -13, cut=2.3, fade=.3); s(106.72, 'g:clap-2', -12); s(106.62, 'g:tambourine-3', -13)
for i in range(6): s(106.95 + i * .27, ('m:064', 'm:065', 'g:doorClose_2')[i % 3], -13, pan=(-.5, .5, 0)[i % 3])
s(108.72, 'g:creak1', -12)
# --- a soft air pass under each fast camera move (peak on the middle of the move)
mv = [w('nagulat') - .13, w('may') + .13, w('bote') + .01, w('mang') + .1, w('gamit') + .3, w('pisi') + .12, w('hoy') + .05, w('malunod') + .1, 20.1, w('mas', 21) + .03, w('kaysa') + .46, w('ngumiti') + .05, w('nagkabit') + .06, w('eye-hook') + .16, w('pinadaan') + .06, w('itinali') + .08, w('kabilang') + .1, w('maya-maya') + .2, w('at', 48.6) + .05, w('dahan-dahang', 50.8) + .1, w('ang', 54.3) + .22, w('gravity', 55) + .02, w('kapag', 57) + .1, w('mabigat') + .1, w('hinihila', 64) + .1, w('walang', 69.8) + .08, 72.2, 72.55, w('hindi', 75) + .06, w('sakto') + .06, w('dagdagan') + .1, w('kinagabihan') + .1, w('malakas', 83) + .14, 89.45, w('bukas') - .05, w('kaya', 94) + .06, w('samantala') + .16, 98.3, w('tahimik', 99) + .1, w('habang', 103) + .1, 106.45, 106.95, 108.5]
for i, t in enumerate(mv): s(t, ('m:001', 'm:008', 'm:002', 'm:005', 'm:009', 'm:003')[i % 6], -15 if i % 3 else -13, al='pk', pan=(-.35, .35)[i % 2])
def find(n):
    p = glob.glob(f'{SFX}/game-sound-effects/**/{n[2:]}.mp3', recursive=True) if n[0] == 'g' else glob.glob(f'{SFX}/media-cut-workbench-sounds-sfx/**/{n[2:]}-*.wav', recursive=True)
    if not p: raise SystemExit('missing sound ' + n)
    return p[0]
def one(c):
    t, n, g, al, sp, cut, pan, fade = c; a = load(find(n), 2, f'aresample={SR},asetrate={int(SR * sp)},aresample={SR}' if sp != 1 else 'anull'); e = np.abs(a).max(1); k = 240; e = np.convolve(e, np.ones(k) / k, 'same'); on = int(np.argmax(e > e.max() * .25)); pk = int(np.argmax(e)); a0 = max(0, on - 240) if al == 'on' else 0
    a = a[a0:]; ref = (on - a0) if al == 'on' else pk
    if cut: a = a[:int(cut * SR)]
    a = a / (loud(a) + 1e-9) * VR * db(g); f = min(len(a), int(fade * SR)); a = a.copy(); a[-f:] *= np.linspace(1, 0, f)[:, None]; a[:96] *= np.linspace(0, 1, 96)[:, None]; a = a * np.array([1 - max(0, pan), 1 + min(0, pan)]); return int(t * SR) - ref, a, n, t
fx = np.zeros((N, 2))
with ThreadPoolExecutor(8) as ex:
    for i, a, n, t in ex.map(one, C):
        if i < 0: a = a[-i:]; i = 0
        m = min(len(a), N - i)
        if m > 0: fx[i:i + m] += a[:m]
# --- music: (film start, film end, file, start in file, level, fade in, fade out)
M = [(0, 53.80, 'free-colonist.ogg', 8.0, -20, .03, .10), (55.80, 81.02, 'free-colonist.ogg', 96.0, -19, .03, .04), (82.35, 96.25, 'lost-city.ogg', 6.0, -19, .5, .35), (96.45, 106.45, 'musicbox.ogg', 1.0, -18, .25, .25), (106.55, D, 'free-colonist.ogg', 203.0, -16, .05, .03)]
mu = np.zeros((N, 2))
for t0, t1, f, s0, g, fi, fo in M:
    a = load(glob.glob(f'{MUS}/**/{f}', recursive=True)[0])[int(s0 * SR):int((s0 + t1 - t0) * SR)]; r = np.sqrt((a ** 2).mean()); a = a / r * VR * db(g); n = len(a); a[:int(fi * SR)] *= np.linspace(0, 1, int(fi * SR))[:, None]; a[-int(fo * SR):] *= np.linspace(1, 0, int(fo * SR))[:, None]; i = int(t0 * SR); m = min(n, N - i); mu[i:i + m] += a[:m]
# music dips 3 dB under speech and lifts 3 dB in the gaps
g = np.convolve(np.repeat(act.astype(float), 960), np.ones(9600) / 9600, 'same'); g = np.pad(g, (0, N - len(g)), 'edge'); mu *= db(3 - 4.5 * g)[:, None]
def lim(x, c): a = np.abs(x); return np.where(a <= c * .7, x, np.sign(x) * (c * .7 + c * .3 * np.tanh((a - c * .7) / (c * .3))))
pk = np.abs(vo).max(); mix = vo + lim(fx, pk * .95) + mu; mix = lim(mix, pk * 1.12); mix[-1440:] *= np.linspace(1, 0, 1440)[:, None]; mix *= .85 / np.abs(mix).max()
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', OUT], stdin=subprocess.PIPE); p.communicate(mix.astype(np.float32).tobytes())
f2 = lambda x, m: 20 * np.log10(np.sqrt((x[m] ** 2).mean()) / VR + 1e-9); q = np.repeat(act, 960); q = np.pad(q, (0, N - len(q)))
print(f'{len(C)} effects = {len(C) / D * 10:.1f} per 10 s; under speech: effects {f2(fx, q):.1f} dB, music {f2(mu, q):.1f} dB; in the gaps: music {f2(mu, ~q):.1f} dB')
