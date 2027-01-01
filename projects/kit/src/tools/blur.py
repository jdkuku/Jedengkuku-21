#!/usr/bin/env python3
"""blur.py <frames dir> <out dir> --cuts 0,60,... --total N [--flash 139,140] [--range a-b]: motion blur from the movement between the pictures (optical flow, half-open shutter), one range per shot.
Flash frames stay as they are and split their shot, else their white would be smeared over the neighbours. Finished pictures are skipped. Needs  pip install opencv-python-headless"""
import argparse, os, sys
from concurrent.futures import ProcessPoolExecutor
try: import cv2, numpy as np
except ImportError: sys.exit('STOP: motion blur needs OpenCV:  pip install opencv-python-headless')
P = argparse.ArgumentParser(); P.add_argument('dir'); P.add_argument('out'); P.add_argument('--cuts', default='0'); P.add_argument('--total', type=int, default=0); P.add_argument('--flash', default=''); P.add_argument('--range', default=''); P.add_argument('-j', type=int, default=max(1, min(8, os.cpu_count() or 2))); P.add_argument('--fresh', action='store_true')
rd = lambda p: cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR)


def flow(a, b):
    k = max(1, round(min(a.shape[:2]) / 270)); g = [cv2.cvtColor(cv2.resize(x, None, fx=1 / k, fy=1 / k, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for x in (a, b)]; F = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM).calc(*g, None)
    F = np.dstack([cv2.medianBlur(F[..., c].astype(np.float32), 5) for c in (0, 1)]); return cv2.resize(cv2.GaussianBlur(F, (0, 0), 3), (a.shape[1], a.shape[0])) * k


def one(D, OUT, i, lo, hi, SH=.5, N=13):
    cv2.setNumThreads(1); f = lambda i: f'{D}/f{i:04d}.jpg'; a = rd(f(i)); P = []
    if i < hi and os.path.exists(f(i + 1)): P.append(flow(a, rd(f(i + 1))))
    if i > lo and os.path.exists(f(i - 1)): P.append(-flow(a, rd(f(i - 1))))
    if P:
        F = sum(P) / len(P); h, w = a.shape[:2]; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); s = np.zeros(a.shape, np.float32); L = a.astype(np.float32) ** 2.2
        for u in np.linspace(-SH / 2, SH / 2, N): s += cv2.remap(L, X + F[..., 0].astype(np.float32) * float(u), Y + F[..., 1].astype(np.float32) * float(u), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        a = np.clip((s / N) ** (1 / 2.2), 0, 255).astype(np.uint8)
    p = f'{OUT}/f{i:04d}.jpg'; cv2.imencode('.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 96])[1].tofile(p + '.tmp'); os.replace(p + '.tmp', p); return i


if __name__ == '__main__':
    A = P.parse_args(); os.makedirs(A.out, exist_ok=True); n = A.total or 1 + max(int(p[1:-4]) for p in os.listdir(A.dir) if p.endswith('.jpg')); ints = lambda s: [int(x) for x in s.split(',') if x]
    fl = ints(A.flash); st = sorted({0, *ints(A.cuts), *fl, *[x + 1 for x in fl]}); J = [(i, a, b - 1) for a, b in zip(st, st[1:] + [n]) for i in range(a, min(b, n))]; lo, hi = map(int, A.range.split('-')) if A.range else (0, n); J = [q for q in J if lo <= q[0] <= hi and (A.fresh or not os.path.exists(f'{A.out}/f{q[0]:04d}.jpg'))]
    miss = [q[0] for q in J if not os.path.exists(f'{A.dir}/f{q[0]:04d}.jpg')]
    if miss: sys.exit(f'STOP: {len(miss)} frames are not rendered yet (first: {miss[0]})')
    with ProcessPoolExecutor(A.j) as ex:
        for k, _ in enumerate(ex.map(one, [A.dir] * len(J), [A.out] * len(J), *zip(*J), chunksize=4) if J else []):
            if k % 300 == 299: print(k + 1, 'of', len(J), flush=True)
    print(len(J), 'pictures blurred ->', A.out)
