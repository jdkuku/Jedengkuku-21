#!/usr/bin/env python3
"""check.py <frames dir> <a> <b> [--cuts 0,60,..] [--sheet out.jpg]
Finds what the eye misses in single frames: missing, black or frozen pictures, one-frame flashes, a picture that jumps again right before or after a cut.
A hit is a place to LOOK at, not always a fault: a hit with camera shake, lightning or a very fast move can be wanted."""
import argparse, os, sys; from concurrent.futures import ProcessPoolExecutor; import numpy as np; from PIL import Image, ImageDraw
P = argparse.ArgumentParser(); P.add_argument('dir'); P.add_argument('a', type=int); P.add_argument('b', type=int); P.add_argument('--cuts', default=''); P.add_argument('--sheet')


def rd(p):
    try: im = Image.open(p); im.draft('RGB', (270, 270)); return np.asarray(im.convert('RGB').resize((96, 96), Image.BOX), dtype=np.int16)
    except Exception: return None


def main():
    A = P.parse_args(); f = lambda i: f'{A.dir}/f{i:04d}.jpg'; N = list(range(A.a, A.b + 1)); cuts = {int(c) for c in A.cuts.split(',') if c}
    with ProcessPoolExecutor(max(1, min(4, os.cpu_count() or 1))) as ex: X = dict(zip(N, ex.map(rd, map(f, N), chunksize=32)))
    miss = [i for i in N if X[i] is None]; D = {i: float(np.abs(X[i] - X[i - 1]).mean()) for i in N[1:] if X[i] is not None and X[i - 1] is not None}
    black = [i for i in N if X[i] is not None and X[i].mean() < 6]; still = [i for i, d in D.items() if d < .02]; flash = []; near = []
    bl = lambda a, b: np.abs(a - b).mean(2).reshape(8, 12, 8, 12).mean((1, 3)).max()
    for i in N[1:-1]:
        if any(X[k] is None for k in (i - 1, i, i + 1)): continue
        u, v, w = D[i], D[i + 1], float(np.abs(X[i + 1] - X[i - 1]).mean())
        if min(u, v) > 4 and min(u, v) > 1.6 * w: flash.append(i)
    for c in sorted(cuts):
        if not all(X.get(k) is not None for k in range(c - 3, c + 3)): continue
        J = [bl(X[c + k], X[c + k + 1]) for k in (-3, -2, -1, 0, 1)]
        if J[3] > 22 and J[3] > 1.8 * J[4]: near.append(c + 1)
        if J[1] > 22 and J[1] > 1.8 * J[0]: near.append(c - 1)
    extra = [i for i, d in D.items() if d > 24 and i not in cuts and i not in flash] if cuts else []
    say = lambda n, L: print(f'{"ok " if not L else "LOOK"} {n}: ' + (', '.join(f'{i} ({i / 30:.2f} s)' for i in L[:14]) + (' ...' if len(L) > 14 else '') if L else 'none'))
    print(f'{len(N)} frames, {len(cuts)} shots'); say('missing', miss); say('black', black); say('frozen', still); say('one-frame flashes', flash); say('jumps next to a cut', near); say('sudden changes inside a shot', extra)
    bad = (flash + near + extra)[:12]
    if A.sheet and bad:
        R = []
        for i in bad:
            row = [Image.open(f(k)).convert('RGB') for k in (i - 1, i, i + 1) if os.path.exists(f(k))]; h = 300; row = [r.resize((round(r.width * h / r.height), h)) for r in row]; im = Image.new('RGB', (sum(r.width + 4 for r in row), h + 24), '#111'); x = 0
            for r in row: im.paste(r, (x, 24)); x += r.width + 4
            ImageDraw.Draw(im).text((4, 6), f'frame {i}: before, itself, after', fill='yellow'); R.append(im)
        c = 2; W = max(r.width for r in R); S = Image.new('RGB', (c * (W + 8), -(-len(R) // c) * 332), '#111')
        for k, r in enumerate(R): S.paste(r, (k % c * (W + 8), k // c * 332))
        S.save(A.sheet, quality=88); print('look at', A.sheet)
    sys.exit(1 if miss or black else 0)


if __name__ == '__main__': main()
