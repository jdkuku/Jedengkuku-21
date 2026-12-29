#!/usr/bin/env python3
"""glitch.py <frames dir> <a> <b> [sheet.jpg]: looks for faults that last one or two frames.
flick  = a block that jumps away and comes straight back (popping, z-fighting, flashing)
hole   = pure black / NaN-looking pixels that were not there a frame earlier
frozen = two neighbouring frames that are the same
missing = frame files that are not there"""
import sys, os, numpy as np
from PIL import Image, ImageDraw
from concurrent.futures import ProcessPoolExecutor
D, A, B = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); P = lambda f: f'{D}/f{f:04d}.jpg'; _s = Image.open(P(A)).size; W, H, K = (480, 270, 10) if _s[0] > _s[1] else (270, 480, 10)
def rd(f):
    try: return np.asarray(Image.open(P(f)).convert('RGB').resize((W, H), Image.BOX), np.float32)
    except Exception: return None
def job(r):
    a, b = r; o = []; X = {f: rd(f) for f in range(a - 1, b + 2) if A <= f <= B}
    blk = lambda d: np.abs(d).mean(2).reshape(H // K, K, W // K, K).mean((1, 3))
    for f in range(a, b + 1):
        c = X.get(f)
        if c is None: o.append((f, 'missing', 999, 0, 0)); continue
        p, n = X.get(f - 1), X.get(f + 1)
        if p is not None and np.abs(c - p).mean() < .02: o.append((f, 'frozen', 50, 0, 0))
        if p is not None and ((c.max(2) < 1).sum() - (p.max(2) < 1).sum()) > 150: o.append((f, 'hole', 60, 0, 0))
        if p is None or n is None: continue
        dp, dn, pn = blk(c - p), blk(c - n), blk(p - n); q = np.minimum(dp, dn) - pn * 1.0; g = np.abs(c - p).mean()
        if g < 14:
            j, i = np.unravel_index(q.argmax(), q.shape); o.append((f, 'flick', float(q[j, i]), i * K, j * K))
    return o
if __name__ == '__main__':
    n = 40; R = [(a, min(B, a + n - 1)) for a in range(A, B + 1, n)]
    with ProcessPoolExecutor(4) as ex: O = [x for r in ex.map(job, R) for x in r]
    bad = [x for x in O if x[1] != 'flick']; fl = sorted([x for x in O if x[1] == 'flick'], key=lambda x: -x[2]); print('missing/frozen/hole:', bad[:20] or 'none'); print('strongest one-frame jumps (frame, size, x, y of', f'{W}x{H}):', [(f, round(v, 1), int(x), int(y)) for f, _, v, x, y in fl[:16]])
    if len(sys.argv) > 4:  # crops of the worst places: before, that frame, after
        S = []; used = []
        for f, _, v, x, y in fl:
            if any(abs(f - g) < 4 and abs(x - a) < 60 and abs(y - b) < 60 for g, a, b in used): continue
            used.append((f, x, y)); row = Image.new('RGB', (3 * 320 + 8, 180))
            for k in (-1, 0, 1):
                im = Image.open(P(min(B, max(A, f + k)))).convert('RGB'); s = im.width / W; cx, cy = (x + K / 2) * s, (y + K / 2) * s; w = im.width / (4 if W > H else 2.2); h = w * 9 / 16; bx = max(0, min(im.width - w, cx - w / 2)), max(0, min(im.height - h, cy - h / 2)); row.paste(im.crop((int(bx[0]), int(bx[1]), int(bx[0] + w), int(bx[1] + h))).resize((320, 180)), ((k + 1) * 324, 0))
            ImageDraw.Draw(row).text((4, 4), f'{f}  {v:.1f}', fill='yellow'); S.append(row)
            if len(S) >= 16: break
        sh = Image.new('RGB', (2 * 976, 184 * ((len(S) + 1) // 2)))
        for i, r in enumerate(S): sh.paste(r, (i % 2 * 976, i // 2 * 184))
        sh.save(sys.argv[4], quality=92)
