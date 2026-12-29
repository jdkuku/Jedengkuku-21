#!/usr/bin/env python3
"""mix.py <voice.wav> <sfx dir> <music dir> <out.wav> [seconds]
Voice + recorded music beds + recorded sound effects, every effect aligned to its picture event.
Effects: 'g:name' = game-sound-effects/**/name.mp3, 'm:001' = media-cut-workbench-sounds-sfx/**/001-*.wav (both CC0).
Levels are dB relative to the voice's own speech level. Nothing here is synthesized."""
import sys, glob, json, subprocess, os, re, numpy as np
from concurrent.futures import ThreadPoolExecutor
VO, SFX, MUS, OUT = sys.argv[1:5]; D = float(sys.argv[5]) if len(sys.argv) > 5 else 109.0; SR = 48000; N = int(D * SR); HERE = os.path.dirname(os.path.abspath(__file__))
W = [] if os.environ.get('NOVO') else json.load(open((os.environ.get('PROJ') or HERE) + '/web/timing.json'))['words']; nz = lambda s: re.sub(r"[^a-z']", '', s.lower())
def w(x, frm=0): return next(k['s'] for k in W if nz(k['w']) == nz(x) and k['s'] >= frm - .01)
def load(p, ch=2, af='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-af', af, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).astype(np.float64)
db = lambda x: 10 ** (x / 20)
def loud(a, win=.05):  # loudest short window
    m = (a ** 2).mean(1); k = int(win * SR); c = np.cumsum(np.concatenate([[0], m])); return np.sqrt(((c[k:] - c[:-k]) / k).max()) if len(m) > k else np.sqrt(m.mean())
vo = np.zeros((N, 2)) if os.environ.get('NOVO') else load(VO)[:N]; vo = np.pad(vo, ((0, N - len(vo)), (0, 0))); fr = np.sqrt((vo[:N // 960 * 960].reshape(-1, 960, 2) ** 2).mean((1, 2))); act = fr > fr.max() * .08; VR = np.sqrt((fr[act] ** 2).mean()) if act.any() else .1
if os.environ.get('NOVO'): vo = np.zeros((N, 2)); act = act & False; VR = .10  # a film without a voice (first argument is not used)
C = []  # (time, sound, level dB, {options}); align: 'on' attack on the event, 'pk' loudest moment on the event
def s(t, n, g=-11, al='on', sp=1.0, cut=None, pan=0.0, fade=.05): C.append((t, n, g, al, sp, cut, pan, fade))
PROJ = os.environ.get('PROJ') or HERE; exec(compile(open(PROJ + '/cues.py').read(), 'cues.py', 'exec'))  # the film's own cue list and music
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
mu = np.zeros((N, 2))
for t0, t1, f, s0, g, fi, fo in M:  # a bed can also be a recorded sound such as rain ('g:' or 'm:' name)
    a = load(find(f) if f[1:2] == ':' else glob.glob(f'{MUS}/**/{f}', recursive=True)[0])[int(s0 * SR):int((s0 + t1 - t0) * SR)]; r = np.sqrt((a ** 2).mean()); a = a / r * VR * db(g); n = len(a); a[:int(fi * SR)] *= np.linspace(0, 1, int(fi * SR))[:, None]; a[-int(fo * SR):] *= np.linspace(1, 0, int(fo * SR))[:, None]; i = int(t0 * SR); m = min(n, N - i); mu[i:i + m] += a[:m]
# music dips 3 dB under speech and lifts 3 dB in the gaps
g = np.convolve(np.repeat(act.astype(float), 960), np.ones(9600) / 9600, 'same'); g = np.pad(g, (0, N - len(g)), 'edge'); mu *= db(3 - 4.5 * g)[:, None]
def lim(x, c): a = np.abs(x); return np.where(a <= c * .7, x, np.sign(x) * (c * .7 + c * .3 * np.tanh((a - c * .7) / (c * .3))))
pk = np.abs(vo).max() or .75; mix = vo + lim(fx, pk * .95) + mu; mix = lim(mix, pk * 1.12); mix[-1440:] *= np.linspace(1, 0, 1440)[:, None]; mix *= .85 / np.abs(mix).max()
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', OUT], stdin=subprocess.PIPE); p.communicate(mix.astype(np.float32).tobytes())
f2 = lambda x, m: 20 * np.log10(np.sqrt((x[m] ** 2).mean()) / VR + 1e-9); q = np.repeat(act, 960); q = np.pad(q, (0, N - len(q)))
print(f'{len(C)} effects = {len(C) / D * 10:.1f} per 10 s; under speech: effects {f2(fx, q):.1f} dB, music {f2(mu, q):.1f} dB; in the gaps: music {f2(mu, ~q):.1f} dB')
if os.environ.get('CHECK'):  # half-second windows in which the effects come within CHECK dB of the voice while someone speaks, or the sound is empty
    h = SR // 2; q2 = lambda x: np.sqrt((x[:N // h * h].reshape(-1, h, 2) ** 2).mean((1, 2))) + 1e-9; a, b, c = q2(vo), q2(fx), q2(mu); sp = q[:N // h * h].reshape(-1, h).mean(1) > .6; d = 20 * np.log10(b / a)
    print('loud effects under speech:', [(round(i / 2, 1), round(float(d[i]), 1), '+'.join(n for t, n, *_ in C if i / 2 - .45 < t < i / 2 + .45)) for i in np.argsort(-np.where(sp, d, -99))[:24] if d[i] > -float(os.environ['CHECK'])]); print('no music and no voice at:', [round(i / 2, 1) for i in range(len(a)) if 20 * np.log10(max(a[i], b[i], c[i]) / VR) < -34])
