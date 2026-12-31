#!/usr/bin/env python3
"""grapiks.py <titles.json> <out dir> <frames> [w h]: transparent pictures with place titles and a speed box, to lay over the graded film.
titles.json: [{"t0": s, "t1": s, "ulo": "MASIPAG - BAYAN", "oras": "6:12 NG UMAGA"} or {"t0", "t1", "bilis": [[t, km/h], ...]}]. Measured on the study: bold white, dark shadow, yellow bar, fades in about .13 s."""
import json, os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
T, OUT, N = json.load(open(sys.argv[1])), sys.argv[2], int(sys.argv[3]); W, H = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (1080, 1920); os.makedirs(OUT, exist_ok=True); HERE = os.path.dirname(os.path.abspath(__file__)); F = lambda z: ImageFont.truetype(HERE + '/../bote/web/LilitaOne.ttf', int(z * W / 1080)); K = W / 1080
def shade(L):
    a = L.split()[3]; s = Image.new('RGBA', L.size, (14, 8, 22, 0)); s.putalpha(a.filter(ImageFilter.GaussianBlur(9 * K)).point(lambda v: min(255, int(v * 1.5)))); return Image.alpha_composite(s, L)
C = {}
def pamagat(e, k):
    key = (e['ulo'], e.get('oras'), round(k, 3))
    if key not in C:
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); x, y = 70 * K, 250 * K; d.rectangle([x, y + 4 * K, x + 12 * K, y + (4 + 132 * k) * K], fill='#ffd43b'); d.text((x + 34 * K - 26 * K * (1 - k), y - 4 * K), e['ulo'], font=F(72), fill='#ffffff', stroke_width=int(4 * K), stroke_fill='#17101c'); d.text((x + 36 * K - 40 * K * (1 - k), y + 82 * K), e['oras'], font=F(44), fill='#ffd43b', stroke_width=int(3 * K), stroke_fill='#17101c'); C[key] = shade(L)
    return C[key]
def bilis(e, t):
    v = int(round(np.interp(t, *zip(*e['bilis'])))); key = ('b', v)
    if key not in C:
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); x, y = W - 300 * K, 250 * K; d.rounded_rectangle([x, y, x + 230 * K, y + 176 * K], 26 * K, fill=(20, 14, 26, 205), outline='#ffd43b', width=int(5 * K)); d.text((x + 115 * K, y + 66 * K), str(v), font=F(104), fill='#ffffff', anchor='mm'); d.text((x + 115 * K, y + 142 * K), 'KM/H', font=F(38), fill='#ffd43b', anchor='mm'); C[key] = shade(L)
    return C[key]
nil = Image.new('RGBA', (W, H), (0, 0, 0, 0)); nil.save(f'{OUT}/nil.png')
for i in range(N):
    t = i / 30; im = None
    for e in T:
        if e['t0'] <= t < e['t1']:
            a = min(1, (t - e['t0'] + 1 / 30) / .133, (e['t1'] - t) / .133); L = (pamagat(e, a) if 'ulo' in e else bilis(e, t)).copy()
            if a < 1: L.putalpha(L.split()[3].point(lambda v: int(v * a)))
            im = L if im is None else Image.alpha_composite(im, L)
    p = f'{OUT}/g{i:04d}.png'
    if im is None:
        if not os.path.lexists(p): os.symlink('nil.png', p)
    else: im.save(p, compress_level=1)
print(N, 'pictures')
