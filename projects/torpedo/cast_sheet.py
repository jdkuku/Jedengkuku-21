#!/usr/bin/env python3
"""cast_sheet.py <frames dir from mode=cast, 1080 wide> <picture with the walnut> <out.png>: everybody by day, the captain and the hero with three faces each, the rest of the crew, the raid at night (needs Pillow)"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
SRC, WAL, OUT = sys.argv[1:4]; F = os.path.dirname(os.path.abspath(__file__)) + '/../bote/web/LilitaOne.ttf'; f = lambda s: ImageFont.truetype(F, s); INK = '#1b1413'
W, H = 1080, 1920; im = Image.new('RGB', (W, H), '#fff1d2'); d = ImageDraw.Draw(im)
def tx(x, y, s, z, a='mm', st=8, c='white'): d.text((x, y), s, font=f(z), fill=c, stroke_width=st, stroke_fill=INK, anchor=a)
def put(p, x, y, w, h, box):  # box: left, top, right as parts of the picture's width/height; the height follows
    a = Image.open(p).convert('RGB'); l, t, r = box; x0, x1 = l * a.width, r * a.width; y0 = t * a.height; y1 = y0 + (x1 - x0) * h / w; a = a.crop((round(x0), round(y0), round(x1), round(y1))).resize((w, h), Image.LANCZOS); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 20, fill=255); im.paste(a, (x, y), m); d.rounded_rectangle((x, y, x + w - 1, y + h - 1), 20, outline=INK, width=6)
P = lambda k: f'{SRC}/f{k:04d}.jpg'
tx(W / 2, 54, 'TORPEDO: CAST SHEET', 70, st=10)
put(P(0), 14, 104, 1052, 384, (0, .375, 1))
for i, (n, r, c, q) in enumerate([('KAPITAN', 'Gustong pabagsakin ang tren. Violet kapag galit', '#b9762a', [(P(k), .15) for k in (10, 11, 12)]), ('TINO', 'Bida: may supot ng walnut, kulang ng isang ngipin', '#2b6fb3', [(P(20), .16), (WAL, .56), (P(22), .16)])]):
    y = 498 + i * 330; d.rounded_rectangle((14, y, W - 14, y + 320), 28, fill=c, outline=INK, width=6); tx(38, y + 34, n, 48, 'lm', 6); tx(60 + d.textlength(n, font=f(48)), y + 38, r, 27, 'lm', 4)
    for j, (k, v) in enumerate(q): put(k, 30 + j * 343, y + 64, 334, 244, (0, v, 1))
R = [('DODONG', 30), ('PEPITO', 31), ('TATA BERTING', 32), ('KIKO', 33), ('LOLO SIMON', 34), ('IPE', 35), ('PITO', 36), ('GUWARDIYA', 37)]
for i, (n, k) in enumerate(R):
    x, y = 14 + (i % 4) * 265, 1160 + (i // 4) * 258; put(P(k), x, y, 257, 250, (0, .11, 1)); tx(x + 128, y + 228, n, 28, st=5)
put(P(1), 14, 1678, 1052, 230, (0, .385, 1)); tx(34, 1706, 'HATINGGABI: ANG WALO', 32, 'lm', 6)
im.save(OUT)
