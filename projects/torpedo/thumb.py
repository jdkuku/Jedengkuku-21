#!/usr/bin/env python3
"""thumb.py <stills with people> <without people> <out.jpg> <walnut|pindot|tren> <people without shadows>: light, sparks and the headline (behind the heads) on the posters of web/thumb.js. 1080 x 1920.
Stills, 2160 px wide: ?mode=thumb frames 0-2, and the same with &wala=1 and &wala=2. The picture and lettering tools are those of ../init/thumb.py."""
import os; exec(compile(open(os.path.dirname(os.path.abspath(__file__)) + '/../init/thumb.py').read(), 'init/thumb.py', 'exec'))
def still(f):
    """the still, and the outline of its people: where the pictures without shadows differ"""
    a, b, c = [arr(Image.open('%s/f%04d.jpg' % (d, f)).convert('RGB').resize((W, H), Image.LANCZOS)) for d in (DA, DB, sys.argv[5])]; m = Image.fromarray(((np.abs(c - b).max(2) > .075) * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(7)); return a, m
def lift(A, cx, cy, rx, ry, k):
    """brighter, clearer round one place"""
    g = np.exp(-(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2))[..., None] * k; return np.clip(A * (1 + g), 0, 1)
if kind == 'walnut':  # the nut in his hand, the train in the air
    A, m = still(0); M = solid(m); A = rich(A, 1.2, 1.18); up = np.clip(1 - Y / 520, 0, 1)[..., None]; A = mixa(A, A * np.array([.72, .52, .58]), .75 * up * (1 - M)); A = screen(A, rays(520, 620, 11, [1, .62, .20], .34, 120, 1250) * (1 - M)); A = screen(A, glow(520, 660, 520, 330, [1, .52, .12], .30) * (1 - M)); A = halo(A, M, [1, .76, .36], 30, .95); A = screen(A, dots(170, [1, .58, .14], (3, 9), lambda r: (r.uniform(10, 1070), r.uniform(330, 1250)), 1.6, seed=9, power=1.0) * (1 - .8 * M))
    A = sharp(vig(A, .42)); words('WALNUT', 250, 540, 170, GOLD, 2, 23); words('LANG?!', 200, 560, 384, SNOW, 2, 21); finish(A, M, (255, 130, 30), .45)
if kind == 'pindot':  # who will press the button?
    A, m = still(1); M = solid(m); A = rich(A, .8, 1.16); A = screen(A, glow(352, 520, 250, 250, [1, .86, .50], .35) * (1 - M)); A = screen(A, glow(940, 1690, 170, 150, [1, .16, .06], .16) * (1 - M)); A = screen(A, dots(70, [1, .72, .34], (2, 6), lambda r: (r.uniform(10, 1070), r.uniform(900, 1850)), 1.0, seed=3, power=.7) * (1 - M)); A = sharp(vig(A, .44, .20)); words('SINO ANG', 178, 540, 128, SNOW, 2, 20); words('PIPINDOT?!', 188, 540, 316, FIRE, 2, 21); arrow((880, 1170), (1010, 1330), (965, 1560), 46, (255, 46, 40)); finish(A, None, (255, 150, 60), .30)
if kind == 'tren':  # a submarine against a train
    A, m = still(2); M = solid(m); A = rich(A, 1.4, 1.20); up = np.clip(1 - Y / 760, 0, 1)[..., None]; A = mixa(A, A * np.array([.62, .74, .70]), .8 * up); A = screen(A, rays(540, 780, 12, [1, .90, .46], .26, 200, 1300) * (1 - M)); A = screen(A, glow(540, 760, 620, 380, [1, .78, .34], .20) * (1 - M)); A = halo(A, M, [1, .95, .74], 28, 1.0); A = sharp(vig(A, .42)); words('SUBMARINE', 180, 540, 160, SNOW, 2, 21); words('VS TREN?!', 214, 540, 366, FIRE, 2, 23); finish(A, M, (255, 190, 80), .35)
