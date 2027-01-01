#!/usr/bin/env python3
"""liwanag.py <frames dir> <liwanag.txt> --cuts 0,60,... --total N [--lut grade.cube]: how bright is every shot after the grade? Dark shots get a little gamma, so that faces can be read on a phone in daylight; bright ones stay.
Writes ONE filter for ffmpeg (an eq per step of brightness, switched on for the frames of its shots). Delete the file, or empty it, to have no lift."""
import argparse, sys, numpy as np
from pathlib import Path
from PIL import Image
P = argparse.ArgumentParser(); P.add_argument('dir'); P.add_argument('out'); P.add_argument('--cuts', default='0'); P.add_argument('--total', type=int, required=True); P.add_argument('--lut'); P.add_argument('--goal', type=float, default=.30); A = P.parse_args()
T = None
if A.lut: q = [l.split() for l in open(A.lut) if l[:1].isdigit() or l[:1] == '-']; n = round(len(q) ** (1 / 3)); T = np.array(q, float).reshape(n, n, n, 3)  # blue, green, red


def mean(i):  # middle of the picture counts most
    p = Path(A.dir) / f'f{i:04d}.jpg'
    if not p.exists(): return None
    a = np.asarray(Image.open(p).convert('RGB').resize((96, 96)), float) / 255
    if T is not None: k = np.rint(a * (len(T) - 1)).astype(int); a = T[k[..., 2], k[..., 1], k[..., 0]]
    L = a @ [.2126, .7152, .0722]; y, x = np.mgrid[-1:1:96j, -1:1:96j]; w = np.exp(-(x ** 2 + y ** 2)); return float((L * w).sum() / w.sum())


c = [int(x) for x in A.cuts.split(',')] + [A.total]; B = {}
for a, b in zip(c, c[1:]):
    m = [v for v in (mean(a + int((b - a) * u)) for u in (.15, .5, .85)) if v is not None]
    if not m: sys.exit(f'STOP: frames {a}-{b - 1} are not rendered yet')
    m = sum(m) / len(m); g = 1 + .42 * min(1, max(0, (A.goal - m) / (A.goal * .7))); g = round(g / .06) * .06
    if g >= 1.05: B.setdefault(round(g, 2), []).append((a, b - 1))
    print(f'frames {a}-{b - 1}: brightness {m:.2f}' + (f' -> gamma {g:.2f}' if g >= 1.05 else ''))
Path(A.out).write_text(','.join(f"eq=gamma={g}:saturation={1 + (g - 1) * .25:.3f}:enable='" + '+'.join(f'between(n,{a},{b})' for a, b in v) + "'" for g, v in sorted(B.items())), 'utf-8'); print(len(B), 'steps ->', A.out)
