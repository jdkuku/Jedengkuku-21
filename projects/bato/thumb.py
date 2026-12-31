#!/usr/bin/env python3
"""thumb.py <still 2160x3840> <out.jpg> <bakal|violet|suporta>: colours, light, sparks round the keystone, and the headline. The picture comes out at 1080 x 1920. The recipe is that of ../palay/thumb.py, for an upright picture."""
import sys, os, math, random; import numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__)); FONT = HERE + '/../bote/web/LilitaOne.ttf'; W, H = 1080, 1920; K = 2; kind = sys.argv[3]
im = Image.open(sys.argv[1]).convert('RGB').resize((W, H), Image.LANCZOS); A = np.asarray(im).astype(np.float32) / 255
blur = lambda a, r: np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255
screen = lambda a, b: 1 - (1 - np.clip(a, 0, 1)) * (1 - np.clip(b, 0, 1)); Y, X = np.mgrid[0:H, 0:W].astype(np.float32); lum = lambda a: (a @ np.array([.30, .59, .11], np.float32))[..., None]
def glow(cx, cy, rx, ry, col, k): return np.exp(-(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2))[..., None] * np.array(col, np.float32) * k
KX, KY = (548, 945) if kind != 'suporta' else (548, 905)  # the keystone
A = np.clip(A + .24 * (A - blur(A, 34)), 0, 1); L = lum(A); A = np.clip(L + (A - L) * 1.12, 0, 1); A = A * (1 + (1 - L) * np.array([-.05, .0, .07]) + L * np.array([.012, .0, -.010])); A = np.clip(A, 0, 1)
hi = np.clip(A - .88, 0, 1) * 1.2; A = screen(A * .985, blur(hi, 22) * .25)
def dots(n, col, size, area, streak=0, soft=(1, 3), seed=1, power=1.0):  # glowing embers or water drops, near ones large and soft
    r = random.Random(seed); out = np.zeros((H, W, 3), np.float32)
    for q in range(3):
        g = Image.new('L', (W, H), 0); d = ImageDraw.Draw(g); m = [1, .5, .16][q]
        for _ in range(int(n * m)):
            x, y = area(r); s = r.uniform(*size) * [.55, 1.1, 2.4][q]; an = r.uniform(-.5, .5) + (r.choice([-1, 1]) * .3 if streak else 0); l = s * (1 + streak * r.random()); v = int(255 * r.uniform(.45, 1) * [1, .85, .55][q]); d.line([(x, y), (x + math.sin(an) * l, y - math.cos(an) * l)], fill=v, width=max(1, int(s))); d.ellipse([x - s / 2, y - s / 2, x + s / 2, y + s / 2], fill=v)
        g = g.filter(ImageFilter.GaussianBlur([.6, soft[0], soft[1]][q])); a = np.asarray(g).astype(np.float32)[..., None] / 255; h = np.asarray(g.filter(ImageFilter.GaussianBlur(9 + 5 * q))).astype(np.float32)[..., None] / 255; c = np.array(col, np.float32); out = screen(out, (a * (c * .80 + .20 * np.array([1, 1.6, .5], np.float32)) * 1.2 + h * c * 1.0) * power)
    return out
A = screen(A, glow(KX, KY, 150, 130, [1, .78, .30], .42)); A = screen(A, glow(540, 760, 700, 260, [1, .62, .16], .12))
def ring(r): a = r.uniform(0, 2 * math.pi); d = r.uniform(70, 330) * r.uniform(.6, 1); return KX + math.cos(a) * d * 1.3, KY - 20 + math.sin(a) * d * .62 - 30
A = screen(A, dots(46, [1, .72, .22], (3, 7), ring, .6, seed=9, power=.8))
v = np.clip(np.hypot((X - W / 2) / (W * .66), (Y - H * .52) / (H * .62)), 0, 1.5)[..., None]; A = A * (1 - .40 * np.clip(v - .62, 0, 1) ** 1.3); A = A * (1 - .30 * np.clip(1 - Y / 520, 0, 1)[..., None] ** 1.1)
A = np.clip(A + .50 * (A - blur(A, 1.3)), 0, 1); im = Image.fromarray((A * 255).astype(np.uint8)).convert('RGBA')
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
RED = [(0, (255, 120, 90)), (.40, (255, 50, 50)), (1, (196, 6, 30))]; GC = (255, 130, 20)
if kind == 'bakal': words('WALANG BAKAL', 134, 540, 184, SNOW, 2, 17); words('BUO PA RIN?!', 160, 540, 362, GOLD, 2, 20); arrow((968, 760), (800, 700), (618, 858), 40, (255, 40, 52))
if kind == 'violet': words('BAKIT DI', 190, 540, 178, SNOW, 2, 19); words('BUMAGSAK?!', 162, 540, 374, FIRE, 2, 20); arrow((968, 760), (800, 700), (618, 858), 40, (255, 40, 52))
if kind == 'suporta': words('INALIS ANG', 172, 540, 180, SNOW, 2, 18); words('SUPORTA?!', 190, 540, 382, RED, 2, 21); GC = (255, 90, 30); arrow((190, 690), (60, 850), (150, 1052), 40, (255, 40, 52))
g = G.resize((W, H), Image.LANCZOS); sh = Image.new('RGBA', (W, H), (4, 4, 12, 0)); sh.putalpha(ImageChops.offset(g, 0, 12).filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * .80))); h1 = np.asarray(g.filter(ImageFilter.GaussianBlur(30))).astype(np.float32)[..., None] / 255
im = Image.fromarray((screen(np.asarray(im.convert('RGB')).astype(np.float32) / 255, h1 * np.array(GC, np.float32) / 255 * .35) * 255).astype(np.uint8)).convert('RGBA'); im.alpha_composite(sh); im.alpha_composite(S.resize((W, H), Image.LANCZOS)); im.convert('RGB').save(sys.argv[2], quality=94, subsampling=0)
