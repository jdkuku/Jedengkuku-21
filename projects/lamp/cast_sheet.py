#!/usr/bin/env python3
"""cast_sheet.py <frames dir from mode=sheet, 1080 wide> <out.png>: one panel per character: full body, name, one line, three expressions (needs Pillow)"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
SRC, OUT = sys.argv[1:3]; F = os.path.dirname(os.path.abspath(__file__)) + '/../bote/web/LilitaOne.ttf'; Z = 2; f = lambda s: ImageFont.truetype(F, s * Z); INK = '#1b1413'; z = lambda *a: tuple(round(v * Z) for v in a)
C = [('LITO', 'Henyo ng kanto: kalmado, laging may sagot', '#2f62df'), ('ALING ROSA', 'Reyna ng ihaw-ihaw: unang tumatawa', '#d02a50'), ('MANONG TANOD', 'Bantay ng kanto: laging may flashlight', '#e0661a'), ('BEBANG', 'Batang naka-pajama: gising pa rin!', '#7b4fd0'), ('MANG BALUT', 'Nagtitinda ng balut: tahimik na usisero', '#2f8a4c')]
W, H0, RH = 1080, 150, 370; im = Image.new('RGB', z(W, H0 + RH * 5 + 20), '#fff3d9'); d = ImageDraw.Draw(im)
d.text(z(W / 2, 74), 'LED LAMP: CAST SHEET', font=f(84), fill='white', stroke_width=9 * Z, stroke_fill=INK, anchor='mm')
for i, (n, r, c) in enumerate(C):
    y = H0 + i * RH; d.rounded_rectangle(z(16, y, W - 16, y + RH - 14), 28 * Z, fill='#ffd98a', outline=INK, width=6 * Z)
    a = Image.open(f'{SRC}/f{i * 4:04d}.jpg'); k = (RH - 28) * Z / a.height; a = a.resize((round(a.width * k), (RH - 28) * Z), Image.LANCZOS); im.paste(a, z(28, y + 7)); d.rounded_rectangle(z(16, y, W - 16, y + RH - 14), 28 * Z, outline=INK, width=6 * Z)
    x0 = 28 + a.width / Z + 14; w = (W - 30 - x0 - 20) // 3
    for j in range(3):
        b = Image.open(f'{SRC}/f{i * 4 + 1 + j:04d}.jpg'); s = b.width / 540; b = b.crop(tuple(round(v * s) for v in (40, 232, 500, 657))); b = b.resize(z(w - 8, (w - 8) * 425 / 460), Image.LANCZOS); x = x0 + j * w
        im.paste(b, z(x, y + 100)); d.rounded_rectangle((z(x - 3, y + 97)[0], z(x, y + 97)[1], z(x, 0)[0] + b.width + 2 * Z, z(0, y + 100)[1] + b.height + 2 * Z), 10 * Z, outline=INK, width=5 * Z)
    d.text(z(x0, y + 34), n, font=f(44), fill=c, stroke_width=5 * Z, stroke_fill='white', anchor='lm'); d.text(z(x0, y + 75), r, font=f(24), fill=INK, anchor='lm')
im.save(OUT); print(im.size)
