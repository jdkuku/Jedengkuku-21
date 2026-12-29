#!/usr/bin/env python3
"""cast_sheet.py <frames dir from mode=sheet, 1080 wide> <out.png>: one panel per character: full body, name, one line, three expressions (needs Pillow)"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
SRC, OUT = sys.argv[1:3]; F = os.path.dirname(os.path.abspath(__file__)) + '/../bote/web/LilitaOne.ttf'; Z = 2; f = lambda s: ImageFont.truetype(F, s * Z); INK = '#1b1413'; z = lambda *a: tuple(round(v * Z) for v in a)
C = [('MANG RAMON', 'Kalmado, marunong: binubutasan ang bagong yero', '#2c7f45', 0), ('TOTO', 'Mayabang na kapitbahay: "SOLID" ang bakod', '#1d57c4', 0)]
W, H0, RH = 1080, 150, 500; im = Image.new('RGB', z(W, H0 + RH * 2 + 20), '#e2f3ff'); d = ImageDraw.Draw(im)
d.text(z(W / 2, 74), 'YERO: CAST SHEET', font=f(84), fill='white', stroke_width=9 * Z, stroke_fill=INK, anchor='mm')
for i, (n, r, c, dy) in enumerate(C):
    y = H0 + i * RH; d.rounded_rectangle(z(16, y, W - 16, y + RH - 14), 28 * Z, fill='#9fdcff', outline=INK, width=6 * Z)
    a = Image.open(f'{SRC}/f{i * 4:04d}.jpg'); k = (RH - 28) * Z / a.height; a = a.resize((round(a.width * k), (RH - 28) * Z), Image.LANCZOS); im.paste(a, z(28, y + 7)); d.rounded_rectangle(z(16, y, W - 16, y + RH - 14), 28 * Z, outline=INK, width=6 * Z)
    x0 = 28 + a.width / Z + 16; w = (W - 30 - x0 - 12) // 3
    for j in range(3):
        b = Image.open(f'{SRC}/f{i * 4 + 1 + j:04d}.jpg'); s = b.width / 540; h = 500 * (RH - 190) / (w - 8); cy = 958 - h / 2 - dy * .4; b = b.crop(tuple(round(v * s) for v in (20, cy - h / 2, 520, cy + h / 2))); b = b.resize(z(w - 8, (w - 8) * h / 500), Image.LANCZOS); x = x0 + j * w
        im.paste(b, z(x, y + 138)); d.rounded_rectangle((z(x - 3, 0)[0], z(0, y + 135)[1], z(x, 0)[0] + b.width + 2 * Z, z(0, y + 138)[1] + b.height + 2 * Z), 10 * Z, outline=INK, width=5 * Z)
    d.text(z(x0, y + 50), n, font=f(64), fill=c, stroke_width=6 * Z, stroke_fill='white', anchor='lm'); d.text(z(x0, y + 105), r, font=f(29), fill=INK, anchor='lm')
im.save(OUT); print(im.size)
