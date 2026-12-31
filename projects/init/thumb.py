#!/usr/bin/env python3
"""thumb.py <folder of stills 2160x3840 with people> <folder without people> <out.jpg> <42|66|aso>: puts the picture together (66: both cars in one picture), light, sparks, ice, and the headline, which goes behind the heads. 1080 x 1920.
Stills: ?mode=thumb frames 0-3, and the same with &wala=1. The lettering tools are those of ../bato/thumb.py."""
import sys, os, math, random; import numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__)); FONT = HERE + '/../bote/web/LilitaOne.ttf'; W, H = 1080, 1920; K = 2; DA, DB, OUT, kind = sys.argv[1:5]; Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
arr = lambda im: np.asarray(im).astype(np.float32) / 255; pic = lambda a: Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)); blur = lambda a, r: arr(pic(a).filter(ImageFilter.GaussianBlur(r)))
screen = lambda a, b: 1 - (1 - np.clip(a, 0, 1)) * (1 - np.clip(b, 0, 1)); lum = lambda a: (a @ np.array([.30, .59, .11], np.float32))[..., None]; mixa = lambda a, b, k: a * (1 - k) + b * k
glow = lambda cx, cy, rx, ry, col, k: np.exp(-(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2))[..., None] * np.array(col, np.float32) * k
def still(f, box=None, size=(W, H)):
    """one still and the outline of its people (0..1): where the picture with and the one without them differ"""
    a, b = [Image.open('%s/f%04d.jpg' % (d, f)).convert('RGB') for d in (DA, DB)]
    if box: a, b = [q.crop(tuple(int(v * a.width / W) for v in box)) for q in (a, b)]
    a, b = [q.resize(size, Image.LANCZOS) for q in (a, b)]; d = np.abs(arr(a) - arr(b)).max(2); m = Image.fromarray(((d > .034) * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.MinFilter(11)); return arr(a), m
def solid(m, keep=9000):
    """fill the holes inside the people and drop the specks round them"""
    from scipy import ndimage as nd
    q = nd.binary_fill_holes(np.asarray(m) > 127); L, n = nd.label(q); s = nd.sum(q, L, range(1, n + 1)); q = np.isin(L, [i + 1 for i, v in enumerate(s) if v > keep]); return arr(Image.fromarray((q * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1)))[..., None]
def rich(A, warm=1.0, sat=1.14):
    A = np.clip(A + .26 * (A - blur(A, 34)), 0, 1); L = lum(A); A = np.clip(L + (A - L) * sat, 0, 1); A = A * (1 + (1 - L) * np.array([-.05, .0, .07]) + L * np.array([.014, .0, -.012]) * warm); return screen(A * .985, blur(np.clip(A - .88, 0, 1) * 1.2, 22) * .25)
def dots(n, col, size, area, streak=0, soft=(1, 3), seed=1, power=1.0):
    """glowing embers, near ones large and soft"""
    r = random.Random(seed); out = np.zeros((H, W, 3), np.float32)
    for q in range(3):
        g = Image.new('L', (W, H), 0); d = ImageDraw.Draw(g)
        for _ in range(int(n * [1, .5, .16][q])):
            x, y = area(r); s = r.uniform(*size) * [.55, 1.1, 2.2][q]; an = r.uniform(-.5, .5); l = s * (1 + streak * r.random()); v = int(255 * r.uniform(.45, 1) * [1, .85, .55][q]); d.line([(x, y), (x + math.sin(an) * l, y - math.cos(an) * l)], fill=v, width=max(1, int(s))); d.ellipse([x - s / 2, y - s / 2, x + s / 2, y + s / 2], fill=v)
        g = g.filter(ImageFilter.GaussianBlur([.6, soft[0], soft[1]][q])); a = arr(g)[..., None]; h = arr(g.filter(ImageFilter.GaussianBlur(9 + 5 * q)))[..., None]; c = np.array(col, np.float32); out = screen(out, (a * (c * .80 + .20 * np.array([1, 1.6, .5], np.float32)) * 1.2 + h * c) * power)
    return out
def ice(n, area, size, seed=1):
    """six-armed snow crystals"""
    r = random.Random(seed); g = Image.new('L', (W * 2, H * 2), 0); d = ImageDraw.Draw(g)
    for _ in range(n):
        x, y = area(r); s = r.uniform(*size) * 2; a0 = r.random() * 1.05; v = int(255 * r.uniform(.6, 1)); w = max(3, int(s * .10)); x *= 2; y *= 2
        for i in range(6):
            a = a0 + i * math.pi / 3; e = (x + math.cos(a) * s, y + math.sin(a) * s); d.line([(x, y), e], fill=v, width=w)
            for q in (.5, .76):
                for z in (-1, 1): p = (x + math.cos(a) * s * q, y + math.sin(a) * s * q); d.line([p, (p[0] + math.cos(a + z * .95) * s * .27, p[1] + math.sin(a + z * .95) * s * .27)], fill=v, width=w)
    g = g.resize((W, H), Image.LANCZOS); return screen(arr(g)[..., None] * np.array([.93, 1, 1], np.float32), arr(g.filter(ImageFilter.GaussianBlur(9)))[..., None] * np.array([.35, .80, 1], np.float32) * 1.1)
def rays(cx, cy, n, col, k, inner=.0, reach=1300, a0=.07):
    a = np.arctan2(Y - cy, X - cx) + a0; r = np.hypot(X - cx, Y - cy); s = np.clip((np.cos(a * n) + .05) * 6, 0, 1); return (s * np.clip((r - inner) / 160, 0, 1) * np.clip(1 - r / reach, 0, 1))[..., None] * np.array(col, np.float32) * k
def vig(A, k=.40, top=.0): v = np.clip(np.hypot((X - W / 2) / (W * .66), (Y - H * .52) / (H * .62)), 0, 1.5)[..., None]; return A * (1 - k * np.clip(v - .62, 0, 1) ** 1.3) * (1 - top * np.clip(1 - Y / 560, 0, 1)[..., None] ** 1.1)
sharp = lambda A: np.clip(A + .50 * (A - blur(A, 1.3)), 0, 1)
# ---------- lettering ----------
S = Image.new('RGBA', (W * K, H * K), (0, 0, 0, 0)); G = Image.new('L', (W * K, H * K), 0)
def ramp(w, h, cols):
    a = np.zeros((h, 3), np.float32); t = np.linspace(0, 1, h)
    for i in range(3): a[:, i] = np.interp(t, [c[0] for c in cols], [c[1][i] for c in cols])
    return Image.fromarray(np.repeat(a[:, None], w, 1).astype(np.uint8))
FIRE = [(0, (255, 246, 130)), (.30, (255, 214, 30)), (.62, (255, 140, 10)), (1, (232, 48, 10))]; SNOW = [(0, (255, 255, 255)), (.55, (255, 255, 255)), (1, (196, 222, 240))]; GOLD = [(0, (255, 250, 150)), (.45, (255, 225, 30)), (1, (255, 172, 0))]; SEA = [(0, (225, 255, 255)), (.45, (120, 240, 250)), (1, (10, 160, 215))]
def words(text, size, cx, cy, cols, tilt=0, out=20, jump=.02, wide=1.0, ink=(22, 12, 14)):
    """every letter a little up or down and turned; thick outline, thick lower edge, light on the upper edge"""
    f = ImageFont.truetype(FONT, size * K); r = random.Random(len(text) * 7 + size); xs, x = [], 0
    for i, ch in enumerate(text): xs.append(x); x += f.getlength(ch) * wide
    P = 90 * K; w, h = int(x) + 2 * P, int(size * K * 1.35) + 2 * P; M = Image.new('L', (w, h), 0)
    for i, ch in enumerate(text):
        if ch == ' ': continue
        g = Image.new('L', (int(f.getlength(ch)) + 2 * P, h), 0); ImageDraw.Draw(g).text((P, P + size * K * 1.02), ch, font=f, fill=255, anchor='ls'); u = (i / max(1, len(text) - 1) - .5); g = g.rotate(r.uniform(-2.2, 2.2), Image.BICUBIC, center=(g.width / 2, h / 2)); M.paste(ImageChops.lighter(M.crop((int(xs[i]), 0, int(xs[i]) + g.width, h)), ImageChops.offset(g, 0, int(size * K * (jump * r.uniform(-1, 1))))), (int(xs[i]), 0))
    bb = M.getbbox(); O = Image.new('L', (w, h), 0); o = out * K
    n = 48; O2 = M
    for i in range(n): O = ImageChops.lighter(O, ImageChops.offset(M, int(round(o * math.cos(i / n * 2 * math.pi))), int(round(o * math.sin(i / n * 2 * math.pi)))))
    for i in range(24): O = ImageChops.lighter(O, ImageChops.offset(M, int(round(o * .55 * math.cos(i / 24 * 2 * math.pi))), int(round(o * .55 * math.sin(i / 24 * 2 * math.pi)))))
    O = O.filter(ImageFilter.GaussianBlur(1.2)); E = O
    for k in range(1, 7): E = ImageChops.lighter(E, ImageChops.offset(O, 0, int(k * 2.4 * K)))
    T = Image.new('RGBA', (w, h), (0, 0, 0, 0)); T.paste(Image.new('RGB', (w, h), ink), (0, 0), E)
    fill = Image.new('RGB', (w, h)); fill.paste(ramp(w, bb[3] - bb[1], cols), (0, bb[1])); sh = ImageChops.subtract(M, ImageChops.offset(M, 0, -int(size * K * .035))).filter(ImageFilter.GaussianBlur(2.2)); lt = ImageChops.subtract(M, ImageChops.offset(M, int(size * K * .008), int(size * K * .026))).filter(ImageFilter.GaussianBlur(1.6))
    fill = Image.composite(Image.new('RGB', (w, h), tuple(int(c * .62) for c in cols[-1][1])), fill, sh.point(lambda v: int(v * .55))); fill = Image.composite(Image.new('RGB', (w, h), (255, 255, 255)), fill, lt.point(lambda v: int(v * .75))); T.paste(fill, (0, 0), M)
    T = T.rotate(tilt, Image.BICUBIC, expand=True); at = (int(cx * K - T.width / 2), int(cy * K - T.height / 2)); S.alpha_composite(T, (max(0, at[0]), max(0, at[1])), (max(0, -at[0]), max(0, -at[1]))); G.paste(255, (at[0], at[1]), T.getchannel('A')) if at[0] >= 0 and at[1] >= 0 else G.paste(255, (max(0, at[0]), max(0, at[1])), T.getchannel('A').crop((max(0, -at[0]), max(0, -at[1]), T.width, T.height))); return (bb[2] - bb[0]) / K
def arrow(p0, p1, p2, w, col, ink=(22, 12, 14)):
    """bent arrow from p0 round p1 to p2, white edge inside the dark one"""
    B = [((1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * p1[1] + u * u * p2[1]) for u in np.linspace(0, 1, 60)]; dx, dy = p2[0] - p1[0], p2[1] - p1[1]; n = math.hypot(dx, dy); dx, dy = dx / n, dy / n; hd = w * 2.0; M = Image.new('L', (W * K, H * K), 0); d = ImageDraw.Draw(M); C = [b for b in B if math.hypot(b[0] - p2[0], b[1] - p2[1]) > hd * .8]
    for i, b in enumerate(C): r = w * (.30 + .22 * i / len(C)) * K; d.ellipse([b[0] * K - r, b[1] * K - r, b[0] * K + r, b[1] * K + r], fill=255)
    bx, by = p2[0] - dx * hd, p2[1] - dy * hd; d.polygon([(p2[0] * K, p2[1] * K), ((bx - dy * hd * .72) * K, (by + dx * hd * .72) * K), ((bx + dy * hd * .72) * K, (by - dx * hd * .72) * K)], fill=255)
    grow = lambda m, o: m.filter(ImageFilter.GaussianBlur(o * K * .55)).point(lambda v: 255 if v > 26 else int(v * 9.8)); w1 = grow(M, 7); w2 = grow(w1, 8); w2 = ImageChops.lighter(w2, ImageChops.offset(w2, 0, 8 * K)); T = Image.new('RGBA', S.size, (0, 0, 0, 0)); T.paste(Image.new('RGB', S.size, ink), (0, 0), w2); T.paste(Image.new('RGB', S.size, (255, 255, 255)), (0, 0), w1); T.paste(Image.new('RGB', S.size, col), (0, 0), M); S.alpha_composite(T); G.paste(255, (0, 0), w2)
RED = [(0, (255, 132, 96)), (.40, (255, 56, 46)), (1, (198, 8, 26))]
def halo(A, M, col, r=26, k=.9): return screen(A, blur(np.repeat(M, 3, 2), r) * (1 - M) * np.array(col, np.float32) * k)
def tag(text, sub, cx, cy, col, dark, tilt=0, size=150):
    """a sticker: a big number on a coloured plate and a word over it"""
    f = ImageFont.truetype(FONT, size * K); g = ImageFont.truetype(FONT, int(size * .42) * K); w = int(max(f.getlength(text), g.getlength(sub)) + size * .55 * K); h = int(size * 1.62 * K); P = 40 * K; T = Image.new('RGBA', (w + 2 * P, h + 2 * P), (0, 0, 0, 0)); d = ImageDraw.Draw(T); R = 34 * K; q = lambda o, c, dy=0: d.rounded_rectangle([P - o * K, P - o * K + dy * K, P + w + o * K, P + h + o * K + dy * K], R + o * K, fill=c)
    q(17, (22, 12, 14, 255), 9); q(17, (22, 12, 14, 255)); q(8, (255, 255, 255, 255)); F = Image.new('L', T.size, 0); ImageDraw.Draw(F).rounded_rectangle([P, P, P + w, P + h], R, fill=255); T.paste(ramp(T.width, T.height, [(0, tuple(min(255, int(c * 1.12) + 14) for c in col)), (.55, col), (1, dark)]), (0, 0), F); top = int(size * .56 * K); B = Image.new('L', T.size, 0); ImageDraw.Draw(B).rounded_rectangle([P, P, P + w, P + h], R, fill=255); ImageDraw.Draw(B).rectangle([0, P + top, T.width, T.height], fill=0); T.paste(Image.new('RGB', T.size, (22, 12, 14)), (0, 0), B); d = ImageDraw.Draw(T)
    d.text((P + w / 2, P + top * .53), sub, font=g, fill=(255, 255, 255), anchor='mm'); d.text((P + w / 2 + size * .04 * K, P + top + (h - top) * .53), text, font=f, fill=(255, 255, 255), anchor='mm', stroke_width=int(size * .045 * K), stroke_fill=dark); T = T.rotate(tilt, Image.BICUBIC, expand=True); at = (int(cx * K - T.width / 2), int(cy * K - T.height / 2)); S.alpha_composite(T, at); G.paste(255, at, T.getchannel('A'))
def finish(A, M, gc, k=.35):
    """letters over the picture A; M (h, w, 1): what stands in front of them"""
    g = G.resize((W, H), Image.LANCZOS); sh = Image.new('RGBA', (W, H), (4, 4, 12, 0)); sh.putalpha(ImageChops.offset(g, 0, 12).filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * .80))); h1 = arr(g.filter(ImageFilter.GaussianBlur(30)))[..., None]; im = pic(screen(A, h1 * np.array(gc, np.float32) / 255 * k)).convert('RGBA'); im.alpha_composite(sh); im.alpha_composite(S.resize((W, H), Image.LANCZOS)); B = arr(im.convert('RGB')); pic(B if M is None else mixa(B, A, M)).save(OUT, quality=94, subsampling=0)
def fire(A, area, M, k=.5):
    """deeper orange where the heat is"""
    g = area[..., None] * (1 - M) * k; return mixa(A, np.clip(A * np.array([1.10, .80, .42]), 0, 1), g)
if kind == '42':  # 42 degrees outside, and he opens the roof
    A, m = still(0); M = solid(m); A = rich(A); A = fire(A, np.clip(np.exp(-((X - 850) / 215) ** 2 - ((Y - 860) / 330) ** 2) * 1.5, 0, 1), M, .95); A = screen(A, glow(850, 1010, 240, 230, [1, .50, .10], .30) * (1 - M)); A = halo(A, M, [1, .80, .42], 30, .75); baga = lambda r: (r.gauss(850, 135), 1100 - abs(r.gauss(0, 330))); A = screen(A, dots(130, [1, .60, .14], (3, 8), baga, 1.4, seed=4, power=1.0) * (1 - .8 * M)); A = sharp(vig(A)); words('BINUKSAN', 214, 540, 590, SNOW, 2, 21); words('PA?!', 268, 470, 838, FIRE, 2, 24); finish(A, M, (255, 120, 20))
if kind == '66':  # above: shut, 66 degrees. Below: opened first, 27 degrees
    h = 1010; (a, ma), (b, mb) = still(1, (0, 520, W, 520 + h), (W, h)), still(2, (0, 520, W, 520 + h), (W, h)); cut = 944; tl = 70; full = lambda q, y: np.pad(q, ((y, H - y - h), (0, 0), (0, 0)), mode='edge'); A = full(a, 0); B = full(b, H - h); MA = np.pad(solid(ma), ((0, H - h), (0, 0), (0, 0))); MB = np.pad(solid(mb), ((H - h, 0), (0, 0), (0, 0)))
    A = rich(A, 1.6, 1.16); A = A * np.array([1.06, .97, .86]); A = screen(A, glow(420, 330, 620, 420, [1, .36, .04], .26) * (1 - .55 * MA)); A = halo(A, MA, [1, .72, .30], 24, .7); A = screen(A, dots(110, [1, .52, .10], (3, 8), lambda r: (r.uniform(0, W), r.uniform(60, 980)), 1.2, seed=7, power=.9) * (1 - .75 * MA))
    B = rich(B, .2, 1.12); B = B * (np.array([.86, 1.0, 1.12]) * (1 - .6 * MB) + .6 * MB * 1.06); B = screen(B, glow(420, 1430, 640, 420, [.10, .55, .85], .26) * (1 - .8 * MB)); B = halo(B, MB, [.62, .95, 1], 24, .8); B = screen(B, ice(30, lambda r: (r.uniform(20, W - 20), r.uniform(1080, 1880)), (14, 38), seed=5) * (1 - MB) * .9)
    ln = cut + tl * (.5 - X / W) * 2; k = np.clip(Y - ln + .5, 0, 1)[..., None]; A = mixa(A, B, k); e = np.exp(-(np.abs(Y - ln) / 26) ** 2)[..., None]; A = screen(A, e * np.array([1, .95, .8]) * .85 * (1 - MB)); A = np.where(((np.abs(Y - ln) < 9)[..., None]) & (MB < .5), 1.0, A).astype(np.float32); A = sharp(vig(A, .34)); words('30 SEGUNDO', 176, 540, 862, GOLD, 4, 21); words('LANG?!', 178, 762, 1046, SNOW, 4, 20); tag('66°', 'SARADO', 830, 190, (232, 44, 30), (150, 10, 14), -4, 170); tag('27°', 'BINUKSAN', 800, 1420, (28, 150, 226), (8, 74, 150), 4, 176); finish(A, MB * (X < 505)[..., None], (255, 170, 60))
if kind == 'aso':  # even the dog leaves him
    A, m = still(3); M = solid(m); A = rich(A); nilo = np.exp(-(((X - 295) / 190) ** 4 + ((Y - 1080) / 210) ** 4))[..., None]; A = mixa(A, np.clip((mixa(lum(A), A, .86) - .05) * np.array([1.0, 1.16, 1.26]), 0, 1), nilo * M); A = fire(A, np.exp(-(((X - 640) / 430) ** 4 + ((Y - 1010) / 190) ** 4)), M, .55); A = screen(A, glow(715, 1420, 470, 520, [1, .74, .34], .30) * (1 - M)); A = halo(A, M, [1, .92, .70], 26, 1.0); A = screen(A, dots(80, [1, .55, .12], (3, 8), lambda r: (r.uniform(30, 1050), r.uniform(760, 1260)), 1.3, seed=11, power=.9) * (1 - M)); A = sharp(vig(A, .40, .22)); words('PATI ASO,', 196, 540, 286, SNOW, 2, 21); words('LUMIPAT?!', 200, 540, 514, GOLD, 2, 22); finish(A, None, (255, 150, 30))
