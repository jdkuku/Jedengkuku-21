#!/usr/bin/env python3
"""timing.py <script.txt> <timing.json> [--voice voice.wav|mp3] [--method auto|ctc|pauses|estimate]
When is every word of the script spoken? Writes {"words": [{"w","s","e"}, ...], "env": [loudness 30x a second], "dur": seconds}.

  estimate  no recording yet: a guess from the length of the words, good enough to build the storyboard
  pauses    needs only numpy + ffmpeg: finds the pauses in the recording and fits the script between them (usually within 0.1-0.3 s)
  ctc       best (within about 0.05 s): listens with a speech model, forced to the exact script. Needs
            pip install onnxruntime   and the model once:   python tools/timing.py --get-model   (290 MB download)
  auto      ctc when the model is there, else pauses, else estimate

The script must hold EXACTLY the words of the recording. A number or a short form is written [as it is spoken|as it is written]: [nineteen forty-five|1945].
The captions show the written form. Every word also gets the times of its letters ("l"), for the lip-sync of engine bigkas.js: measured with ctc, spread evenly with the other methods."""
import argparse, json, os, re, subprocess, sys, tarfile, unicodedata, urllib.request
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; NAME = 'sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12'; M = HERE / 'model' / NAME
URL = f'https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/{NAME}.tar.bz2'
END = re.compile(r'[.!?\u2026]["\u201d)]*$'); COM = re.compile(r'[,;:\u2014-]["\u201d)]*$')


def words(p):
    t = Path(p).read_text('utf-8-sig').replace('\u2014', '\u2014 ').replace('\u201c', '"').replace('\u201d', '"').replace('\u2019', "'"); W, D = [], []
    for m in re.finditer(r'\[([^|\]]+)\|([^\]]*)\]|(\S+)', t):
        q = [m[3]] if m[3] else m[1].split(); q = [w for w in q if re.search(r'\w', w)]; W += q; D += q if m[3] else [m[2]] + [''] * (len(q) - 1) if q else []
    return W, D
def spread(w, s, e):  # letters dealt out over the word, vowels longer
    q = [c for c in unicodedata.normalize('NFD', w.lower()) if c.isalpha() and not unicodedata.combining(c)]; k = [1.5 if c in 'aeiou' else .8 for c in q]; n = sum(k) or 1; o = []; t = s
    for c, v in zip(q, k): d = (e - s) * v / n; o.append([c, round(t + d * .15, 3), round(t + d * .85, 3)]); t += d
    return o
LET = {}
def weight(w):  # how long a word takes to say, in rough syllables
    s = re.sub(r'[^\w]', '', w.lower()); s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)); return max(1, len(re.findall(r'[aeiouy]', s))) + .12 * len(s)
def load(v, sr): return np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', str(v), '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
def env30(x, sr):
    n = int(len(x) / sr * 30) + 1; e = np.array([np.sqrt((x[max(0, int((i / 30 - .02) * sr)):int((i / 30 + .03) * sr)] ** 2).mean() + 1e-9) for i in range(n)]); return np.clip(e / np.percentile(e, 92), 0, 1)
def level(x, sr=16000):  # dB every 10 ms
    return 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(320) / 320, 'same')[::sr // 100]) + 1e-6)


def estimate(W, rate=7.6):
    t = .15; o = []
    for w in W:
        d = weight(w) / rate; o.append([w, t, t + d]); t += d + (.42 if END.search(w) else .20 if COM.search(w) else .015)
    return o, t + .3


def pauses(W, x):
    """speech runs between the silences; the words are dealt out over them so that lengths fit and sentence ends fall on pauses"""
    e = level(x); top = np.percentile(e, 95); on = e > max(top - 32, -52); R = []; i = 0
    while i < len(on):  # runs of speech, silences under 0.11 s do not count
        if not on[i]: i += 1; continue
        j = i
        while j < len(on) and on[j:j + 11].any(): j += 1
        if j - i > 4: R.append((i / 100, j / 100))
        i = j
    n, m = len(W), len(R); w = np.array([weight(k) for k in W]); c = np.r_[0, np.cumsum(w)]; rate = c[-1] / sum(b - a for a, b in R); gap = [R[k + 1][0] - R[k][1] for k in range(m - 1)] + [9]
    pun = [2 if END.search(k) else 1 if COM.search(k) else 0 for k in W]; B = np.full((m + 1, n + 1), 1e9); B[0, 0] = 0; F = np.zeros((m + 1, n + 1), int)
    for k in range(1, m + 1):
        d = R[k - 1][1] - R[k - 1][0]; want = d * rate; g = gap[k - 1]
        for j in range(1, n + 1):
            lo = max(0, int(np.searchsorted(c, c[j] - want * 2.2 - 8)))
            for i in range(lo, j + 1):  # words i..j-1 in run k
                if B[k - 1, i] >= 1e9: continue
                q = c[j] - c[i]; s = (q - want) ** 2 / (.8 + .5 * want); s += 2.2 * sum(pun[z] == 2 for z in range(i, j - 1)) + .5 * sum(pun[z] == 1 for z in range(i, j - 1))
                if j > i and j < n: s += (0 if pun[j - 1] == 2 else (.3 if g < .35 else 1.5) if pun[j - 1] == 1 else 1.2 + 5 * min(1, g))
                if i == j: s += 1.5 + d * 6
                if B[k - 1, i] + s < B[k, j]: B[k, j] = B[k - 1, i] + s; F[k, j] = i
    o = [None] * n; j = n
    for k in range(m, 0, -1):
        i = F[k, j]; a, b = R[k - 1]; q = c[j] - c[i]
        for z in range(i, j): o[z] = [W[z], a + (c[z] - c[i]) / q * (b - a), a + (c[z + 1] - c[i]) / q * (b - a)]
        j = i
    return o


_S = None
def _score(p):
    global _S; import onnxruntime as ort
    if _S is None: o = ort.SessionOptions(); o.intra_op_num_threads = 1; _S = ort.InferenceSession(str(M / 'model.int8.onnx'), o, providers=['CPUExecutionProvider'])
    s = (p - p.mean()) / np.sqrt(p.var() + 1e-5); r = _S.run(None, {_S.get_inputs()[0].name: s[None]})[0][0]; r = r - r.max(-1, keepdims=True); return r - np.log(np.exp(r).sum(-1, keepdims=True))


def ctc(W, x):
    e = np.convolve(x ** 2, np.ones(3200) / 3200, 'same')[::160]; D = len(x) / 16000; cut = [0.]
    while D - cut[-1] > 17: a = int((cut[-1] + 9) * 100); b = int(min(cut[-1] + 16, D - 1) * 100); cut.append((a + int(e[a:b].argmin())) / 100)  # pieces of 9-16 s, cut in the quietest place
    cut.append(D); P = list(zip(cut, cut[1:]))
    with ProcessPoolExecutor(max(1, min(4, os.cpu_count() or 1))) as ex: O = list(ex.map(_score, [x[int(a * 16000):int(b * 16000)] for a, b in P]))
    L = np.concatenate(O).astype(np.float32); T = np.concatenate([a + (np.arange(len(r)) + .5) * (b - a) / len(r) for (a, b), r in zip(P, O)]); tok = {}
    for l in open(M / 'tokens.txt', encoding='utf8'): a, b = l.rstrip('\n').rsplit(' ', 1); tok[a or ' '] = int(b)
    seq, own, rev = [], [], []
    for i, w in enumerate(W):
        q = [c for c in w.lower() if c in tok and c.isalpha()] or [c for c in unicodedata.normalize('NFD', w.lower()) if c in tok and c.isalpha()]
        if not q: sys.exit(f'STOP: "{w}" has no letters to listen for; write numbers and signs out in words')
        if i: seq.append(tok[' ']); own.append(-1)
        rev.append(q)
        for c in q: seq.append(tok[c]); own.append(i)
    n = len(seq); ext = np.zeros(2 * n + 1, int); ext[1::2] = seq; N = len(ext); E = L[:, ext]; F = len(T); D_ = np.full(N, -1e9, np.float32); D_[0] = E[0, 0]; D_[1] = E[0, 1]; BP = np.zeros((F, N), np.int8); skip = np.zeros(N, bool); skip[2:] = (ext[2:] != 0) & (ext[2:] != ext[:-2])
    for t in range(1, F):  # best path of the exact text through the scores
        st = np.stack([D_, np.r_[-1e9, D_[:-1]], np.where(skip, np.r_[-1e9, -1e9, D_[:-2]], -1e9)]); k = st.argmax(0); D_ = st[k, np.arange(N)] + E[t]; BP[t] = k
    j = N - 1 if D_[N - 1] > D_[N - 2] else N - 2; path = np.zeros(F, int)
    for t in range(F - 1, -1, -1): path[t] = j; j -= int(BP[t, j])
    dt = float(np.median(np.diff(T))); own = np.array(own); o = []; low = []
    for i, w in enumerate(W):
        fr = np.where(np.isin(path, np.where(own == i)[0] * 2 + 1))[0]; o.append([w, T[fr[0]] - dt / 2, T[fr[-1]] + dt / 2]); c = float(np.exp(L[fr, ext[path[fr]]].mean()))
        LET[i] = [[u, round(float(T[q[0]] - dt / 2), 3), round(float(T[q[-1]] + dt / 2), 3)] for u, z in zip(rev[i], np.where(own == i)[0]) for q in [np.where(path == 2 * z + 1)[0]] if len(q)]
        if c < .5: low.append(f'{w} ({T[fr[0]]:.1f} s)')
    if low: print('NOT SURE about:', ', '.join(low), '\n(a few are normal; many in a row = the script differs from the recording there)')
    return snap(o, x)


def snap(o, x):  # begin and end where the sound really begins and ends
    e = level(x); dur = len(x) / 16000
    for i, w in enumerate(o):
        nx = o[i + 1][1] if i + 1 < len(o) else dur; k = int(w[2] * 100)
        while k < len(e) - 1 and k < nx * 100 - 1 and e[k] > -38: k += 1
        w[2] = min(k / 100, nx); pv = o[i - 1][2] if i else 0; k = int(max(0, w[1]) * 100)
        while k < len(e) - 1 and e[k] < -38 and k / 100 < w[2] - .06: k += 1
        q = k
        while q > max(pv * 100, 0) and e[q - 1] > -38 and k - q < 12: q -= 1
        w[1] = max(q / 100, pv)
    return o


def get_model():
    d = HERE / 'model'; d.mkdir(exist_ok=True); p = d / 'model.tar.bz2'; print('downloading 290 MB from', URL)
    def show(b, s, t):
        if t > 0 and b % 400 == 0: print(f'\r{min(100, b * s * 100 // t)} %', end='', flush=True)
    urllib.request.urlretrieve(URL, p, show); print('\nunpacking'); t = tarfile.open(p)
    try: t.extractall(d, filter='data')
    except TypeError: t.extractall(d)
    t.close(); p.unlink(); print('ok:', M)


def main():
    if '--get-model' in sys.argv: return get_model()
    P = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); P.add_argument('script'); P.add_argument('out'); P.add_argument('--voice'); P.add_argument('--method', default='auto', choices=['auto', 'ctc', 'pauses', 'estimate']); a = P.parse_args(); W, D = words(a.script); m = a.method
    if m == 'auto':
        try: import onnxruntime; lib = True
        except ImportError: lib = False
        m = 'estimate' if not a.voice else 'ctc' if lib and M.is_dir() else 'pauses'
    if m != 'estimate' and not a.voice: sys.exit('STOP: no voice recording found (films/<film>/voice.mp3 or .wav)')
    if m == 'ctc' and not M.is_dir(): sys.exit('STOP: the model is not here yet: python tools/timing.py --get-model')
    num = [w for w in W if re.search(r'\d', w)]
    if num and m == 'ctc': print('write these as [spoken|written], for example [nineteen forty-five|1945]:', ', '.join(num))
    if m == 'estimate':
        o, dur = estimate(W); n = int(dur * 30) + 1; env = np.zeros(n)
        for w, s, e in o:
            for i in range(int(s * 30), min(n, int(e * 30) + 1)): env[i] = .35 + .6 * abs(np.sin((i / 30 - s) * 5.6 * np.pi / 1.4))
    else: x = load(a.voice, 16000); dur = len(x) / 16000; o = ctc(W, x) if m == 'ctc' else pauses(W, x); y = load(a.voice, 48000); env = env30(y, 48000); dur = len(y) / 48000
    json.dump({'method': m, 'words': [{'w': w, 's': round(float(s), 3), 'e': round(float(e), 3), **({'d': D[i]} if D[i] != w else {}), 'l': LET.get(i) or spread(w, float(s), float(e))} for i, (w, s, e) in enumerate(o)], 'env': [round(float(v), 2) for v in env], 'dur': round(dur, 4)}, open(a.out, 'w', encoding='utf8'), ensure_ascii=False)
    print(f'{len(o)} words, {dur:.2f} s = {round(dur * 30)} frames, method: {m}\n'); l = ''
    for w, s, e in o:
        l += f'{w}@{s:.2f} '
        if END.search(w) or COM.search(w): print(l, f'-> {e:.2f}'); l = ''
    if l: print(l)
    if m == 'pauses': print('\nCheck two or three words against the recording; for exact timing use the ctc method (see the top of tools/timing.py).')


if __name__ == '__main__': main()
