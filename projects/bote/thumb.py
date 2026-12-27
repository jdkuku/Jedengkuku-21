#!/usr/bin/env python3
"""thumb.py <still.jpg> <out.jpg>  -> headline and arrow on the 1080x1920 thumbnail still"""
import sys, os, math; from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); im = Image.open(sys.argv[1]).convert('RGB'); K = 2; W, H = im.width * K, im.height * K
F = lambda s: ImageFont.truetype(HERE + '/web/LilitaOne.ttf', s * K); L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
def words(t, size, cx, cy, fill, ink, out, rot, halo=None):  # chunky outlined lettering with a drop edge
    f = F(size); b = f.getbbox(t, stroke_width=out * K); pad = 60 * K; w, h = b[2] - b[0] + 2 * pad, b[3] - b[1] + 2 * pad; g = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(g); o = (pad - b[0], pad - b[1])
    if halo: d.text(o, t, font=f, fill=halo, stroke_width=(out + 9) * K, stroke_fill=halo)
    for k in range(12 * K, 0, -1): d.text((o[0], o[1] + k), t, font=f, fill=ink, stroke_width=out * K, stroke_fill=ink)
    d.text(o, t, font=f, fill=fill, stroke_width=out * K, stroke_fill=ink); d.text(o, t, font=f, fill=fill); g = g.rotate(rot, Image.BICUBIC, expand=True); L.alpha_composite(g, (int(cx * K - g.width / 2), int(cy * K - g.height / 2)))
def arrow(p0, p1, p2, w, col, ink):  # curved, growing towards the head
    P = [((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * p1[1] + t * t * p2[1]) for t in [i / 60 for i in range(61)]]
    a = math.atan2(p2[1] - p1[1], p2[0] - p1[0]); hd = w * 1.75; tip = (p2[0] + math.cos(a) * hd * 1.15, p2[1] + math.sin(a) * hd * 1.15); wing = [(p2[0] + math.cos(a + s * math.pi / 2) * hd, p2[1] + math.sin(a + s * math.pi / 2) * hd) for s in (-1, 1)]; d = ImageDraw.Draw(L)
    for grow, c in ((20, '#ffffff'), (11, ink), (0, col)):
        for i, (x, y) in enumerate(P): r = (w * (.42 + .36 * i / 60) / 1 + grow) * K * .8; d.ellipse([x * K - r, y * K - r, x * K + r, y * K + r], fill=c)
        q = [(x * K, y * K) for x, y in (tip, *wing)]; d.polygon(q, fill=c); d.line(q + q[:2], fill=c, width=max(1, int((grow * 1.7 + 14) * K)), joint='curve'); [d.ellipse([x - (grow * .85 + 7) * K, y - (grow * .85 + 7) * K, x + (grow * .85 + 7) * K, y + (grow * .85 + 7) * K], fill=c) for x, y in q]
words('PARA SAAN', 186, 540, 388, '#ffffff', '#1a1210', 15, 2.5); words("'TO?!", 196, 318, 562, '#ffd91f', '#1a1210', 16, 3); arrow((610, 520), (985, 500), (872, 770), 40, '#ff2d37', '#1a1210')
S = L.getchannel('A').filter(ImageFilter.GaussianBlur(14 * K)).point(lambda v: int(v * .55)); sh = Image.new('RGBA', (W, H), (20, 8, 0, 0)); sh.putalpha(S); big = Image.new('RGBA', (W, H), (0, 0, 0, 0)); big.alpha_composite(sh, (0, 8 * K)); big.alpha_composite(L)
im = im.convert('RGBA'); im.alpha_composite(big.resize(im.size, Image.LANCZOS)); im.convert('RGB').save(sys.argv[2], quality=95, subsampling=0)
