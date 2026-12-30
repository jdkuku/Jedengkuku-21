#!/usr/bin/env python3
"""thumb.py <still 3840x2160> <out.jpg> <sunog|lingon|ulam>: light, embers or spray in front of the lens, colours, and the headline. The picture comes out at 1920 x 1080."""
import sys, os, math, random; import numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__)); FONT = HERE + '/../bote/web/LilitaOne.ttf'; W, H = 1920, 1080; K = 2; kind = sys.argv[3]; R = random.Random(5)
im = Image.open(sys.argv[1]).convert('RGB').resize((W, H), Image.LANCZOS); A = np.asarray(im).astype(np.float32) / 255
blur = lambda a, r: np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255
screen = lambda a, b: 1 - (1 - np.clip(a, 0, 1)) * (1 - np.clip(b, 0, 1)); Y, X = np.mgrid[0:H, 0:W].astype(np.float32); lum = lambda a: (a @ np.array([.30, .59, .11], np.float32))[..., None]
def glow(cx, cy, rx, ry, col, k): return np.exp(-(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2))[..., None] * np.array(col, np.float32) * k
# ---------- colours: a little more depth in the middle tones, blue shadows, warm lights ----------
A = np.clip(A + .22 * (A - blur(A, 38)), 0, 1); L = lum(A); A = np.clip(L + (A - L) * 1.10, 0, 1); A = A * (1 + (1 - L) * np.array([-.06, .0, .07]) + L * np.array([.012, .0, -.010])); A = np.clip(A, 0, 1)
hi = np.clip(A - .86, 0, 1) * 1.2; A = screen(A * .985, blur(hi, 26) * .30)
def shafts(cx, cy, col, k, n=16, seed=3):  # light that falls through the clouds
    r = random.Random(seed); a = np.arctan2(Y - cy, X - cx); d = np.hypot(X - cx, Y - cy) / 1500; f = np.zeros((H, W), np.float32)
    for _ in range(n): f += r.uniform(.3, 1) * np.exp(-(((a - r.uniform(.15, math.pi - .15)) / r.uniform(.012, .06)) ** 2))
    return (np.clip(f, 0, 1.4) * np.exp(-d * 2.0) * np.clip(1 - Y / 900, 0, 1))[..., None] * np.array(col, np.float32) * k
def embers(A, n, area, no, seed):  # hot flakes: a yellow core, an orange glow. no(x, y): places that stay clean, such as faces
    r = random.Random(seed); m = Image.new('L', (W * 2, H * 2), 0); far = Image.new('L', (W * 2, H * 2), 0); k = 0
    while k < n:
        x, y = area(r)
        if no(x, y): continue
        k += 1; near = r.random() < .16; s = r.uniform(9, 15) if near else r.uniform(2.2, 6.5); an = r.uniform(0, 6.28); P = [(2 * (x + s * r.uniform(.45, 1) * math.cos(an + q * 1.047)), 2 * (y + s * .72 * r.uniform(.45, 1) * math.sin(an + q * 1.047))) for q in range(6)]; ImageDraw.Draw(far if near else m).polygon(P, fill=255)
    a = np.maximum(np.asarray(m.resize((W, H), Image.LANCZOS)), np.asarray(far.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3.2))) * .9).astype(np.float32)[..., None] / 255; h = sum(blur(np.repeat(a, 3, 2), q) * w for q, w in ((5, 1.0), (16, 1.5), (40, 1.6)))
    A = A * (1 - .55 * np.clip(h[..., :1] * 1.3, 0, .8)) + .55 * np.clip(h[..., :1] * 1.3, 0, .8) * A * np.array([1.15, .72, .42], np.float32); A = screen(A, h * np.array([1, .36, .04], np.float32)); return A * (1 - a) + np.array([1, .86, .38], np.float32) * a
def dots(n, col, size, area, streak=0, soft=(1, 3), seed=1, power=1.0):  # glowing embers or water drops, near ones large and soft
    r = random.Random(seed); out = np.zeros((H, W, 3), np.float32)
    for q in range(3):
        g = Image.new('L', (W, H), 0); d = ImageDraw.Draw(g); m = [1, .5, .16][q]
        for _ in range(int(n * m)):
            x, y = area(r); s = r.uniform(*size) * [.55, 1.1, 2.4][q]; an = r.uniform(-.5, .5) + (r.choice([-1, 1]) * .3 if streak else 0); l = s * (1 + streak * r.random()); v = int(255 * r.uniform(.45, 1) * [1, .85, .55][q]); d.line([(x, y), (x + math.sin(an) * l, y - math.cos(an) * l)], fill=v, width=max(1, int(s))); d.ellipse([x - s / 2, y - s / 2, x + s / 2, y + s / 2], fill=v)
        g = g.filter(ImageFilter.GaussianBlur([.6, soft[0], soft[1]][q])); a = np.asarray(g).astype(np.float32)[..., None] / 255; h = np.asarray(g.filter(ImageFilter.GaussianBlur(9 + 5 * q))).astype(np.float32)[..., None] / 255; c = np.array(col, np.float32); out = screen(out, (a * (c * .80 + .20 * np.array([1, 1.6, .5], np.float32)) * 1.2 + h * c * 1.0) * power)
    return out
if kind == 'sunog':
    A = screen(A, glow(60, 560, 620, 760, [1, .42, .08], .34)); A = screen(A, glow(870, 470, 230, 260, [1, .55, .16], .42)); A = screen(A, shafts(1450, -260, [.75, .88, 1], .30)); A = embers(A, 70, lambda r: (abs(r.gauss(60, 560)), r.uniform(260, 1060)), lambda x, y: ((x - 570) / 290) ** 2 + ((y - 650) / 240) ** 2 < 1 or (x > 850 and y > 600), 4)
if kind == 'lingon':
    A = screen(A, glow(960, 1180, 1200, 420, [1, .40, .08], .30)); A = screen(A, shafts(960, -300, [.75, .90, 1], .34, 20)); A = embers(A, 46, lambda r: (r.uniform(0, W), r.uniform(290, 1070)), lambda x, y: y > 470 and 100 < x < 1900, 6)
if kind == 'ulam':
    A = screen(A, shafts(1500, -260, [.80, .93, 1], .38, 20)); A = screen(A, glow(1450, 330, 700, 240, [.6, .9, 1], .16)); A = screen(A, dots(46, [.75, .92, 1], (3, 7), lambda r: (r.uniform(900, 1920), r.uniform(560, 1080)), .8, seed=9, power=.55))
v = np.clip(np.hypot((X - W / 2) / (W * .62), (Y - H * .52) / (H * .66)), 0, 1.5)[..., None]; A = A * (1 - .42 * np.clip(v - .62, 0, 1) ** 1.3); A = A * (1 - .34 * np.clip(1 - Y / 330, 0, 1)[..., None] ** 1.2)
A = np.clip(A + .55 * (A - blur(A, 1.3)), 0, 1); im = Image.fromarray((A * 255).astype(np.uint8)).convert('RGBA')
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
GC = (255, 120, 20)
if kind == 'sunog': words('BAKIT', 218, 372, 150, SNOW, 2, 21); words('SINUNOG?!', 218, 1262, 146, FIRE, 2, 21)
if kind == 'lingon': words('LUMINGON', 204, 552, 156, SNOW, 2, 21); words('KAYO!', 246, 1502, 146, FIRE, 2, 22)
if kind == 'ulam': words('LIBRENG', 214, 520, 128, SNOW, 2, 21); words('ULAM?!', 250, 1400, 142, GOLD, 2, 22); GC = (30, 120, 190)
g = G.resize((W, H), Image.LANCZOS); sh = Image.new('RGBA', (W, H), (4, 4, 12, 0)); sh.putalpha(ImageChops.offset(g, 0, 12).filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * .80))); h1 = np.asarray(g.filter(ImageFilter.GaussianBlur(34))).astype(np.float32)[..., None] / 255
im = Image.fromarray((screen(np.asarray(im.convert('RGB')).astype(np.float32) / 255, h1 * np.array(GC, np.float32) / 255 * .50) * 255).astype(np.uint8)).convert('RGBA'); im.alpha_composite(sh); im.alpha_composite(S.resize((W, H), Image.LANCZOS))
im.convert('RGB').save(sys.argv[2], quality=94, subsampling=0)
