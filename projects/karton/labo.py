#!/usr/bin/env python3
"""labo.py <frames dir> <out dir> <a-b,c-d>: motion blur from optical flow, half-open shutter, for fast shots. Frames outside the ranges are linked as they are."""
import cv2, numpy as np, os, sys
from concurrent.futures import ProcessPoolExecutor
D, OUT, R = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True); cv2.setNumThreads(1); R = [tuple(map(int, r.split('-'))) for r in R.split(',')]; f = lambda i: f'{D}/f{i:04d}.jpg'
def flow(a, b):
    k = 4; g = [cv2.cvtColor(cv2.resize(x, None, fx=1 / k, fy=1 / k, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for x in (a, b)]; d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); F = d.calc(*g, None); F = np.dstack([cv2.medianBlur(F[..., c].astype(np.float32), 5) for c in (0, 1)]); return cv2.resize(cv2.GaussianBlur(F, (0, 0), 3), (a.shape[1], a.shape[0])) * k
def one(i, lo, hi, SH=.5, N=13):
    a = cv2.imread(f(i)); P = [F for F in (flow(a, cv2.imread(f(i + 1))) if i < hi else None, -flow(a, cv2.imread(f(i - 1))) if i > lo else None) if F is not None]; F = sum(P) / len(P); h, w = a.shape[:2]; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); s = np.zeros(a.shape, np.float32); L = a.astype(np.float32) ** 2.2
    for u in np.linspace(-SH / 2, SH / 2, N): s += cv2.remap(L, X + F[..., 0].astype(np.float32) * float(u), Y + F[..., 1].astype(np.float32) * float(u), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    cv2.imwrite(f'{OUT}/f{i:04d}.jpg', np.clip((s / N) ** (1 / 2.2), 0, 255).astype(np.uint8), [1, 96]); return i, float(np.hypot(F[..., 0], F[..., 1]).mean())
if __name__ == '__main__':
    J = [(i, a, b) for a, b in R for i in range(a, b + 1)]; done = {i for i, _, _ in J}
    for n in sorted(os.listdir(D)):
        if n.endswith('.jpg') and int(n[1:-4]) not in done and not os.path.lexists(f'{OUT}/{n}'): os.symlink(os.path.abspath(f'{D}/{n}'), f'{OUT}/{n}')
    with ProcessPoolExecutor(4) as ex: r = list(ex.map(one, *zip(*J)))
    print(len(r), 'blurred; mean movement px', round(np.mean([v for _, v in r]), 1))
