#!/usr/bin/env python3
"""cast_sheet.py <frames dir from mode=sheet, 1080 wide> <out.png>: both men by their cars, three faces each, the two cars (needs Pillow)"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
SRC, OUT = sys.argv[1:3]; F = os.path.dirname(os.path.abspath(__file__)) + '/../bote/web/LilitaOne.ttf'; f = lambda s: ImageFont.truetype(F, s); INK = '#1b1413'
C = [('PAOLO', 'Kayumanggi, kulot ang buhok. Chill, may shades na naiaangat', '#0f8f88', (4, 2, 3)), ('NILO', 'Maputi, naka-opisina, laging pawisan. Violet kapag galit', '#d8431c', (5, 6, 7))]
W, H = 1080, 1920; im = Image.new('RGB', (W, H), '#fff1d2'); d = ImageDraw.Draw(im); d.text((W / 2, 62), 'HEAT PURGE: CAST SHEET', font=f(76), fill='white', stroke_width=10, stroke_fill=INK, anchor='mm')
def put(p, x, y, w, h, cy):
    a = Image.open(p).convert('RGB'); k = a.width / w; hh = h * k; a = a.crop((0, round(cy * a.height - hh / 2), a.width, round(cy * a.height + hh / 2))).resize((w, h), Image.LANCZOS); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=255); im.paste(a, (x, y), m); d.rounded_rectangle((x, y, x + w - 1, y + h - 1), 22, outline=INK, width=6)
put(f'{SRC}/f0000.jpg', 14, 124, 620, 700, .56); put(f'{SRC}/f0009.jpg', 648, 124, 418, 700, .472)
for i, (n, r, c, q) in enumerate(C):
    y = 840 + i * 535; d.rounded_rectangle((14, y, W - 14, y + 520), 30, fill=c, outline=INK, width=6); d.text((40, y + 46), n, font=f(64), fill='white', stroke_width=7, stroke_fill=INK, anchor='lm'); d.text((60 + d.textlength(n, font=f(64)), y + 52), r, font=f(27), fill='white', stroke_width=4, stroke_fill=INK, anchor='lm')
    for j, k in enumerate(q): put(f'{SRC}/f{k:04d}.jpg', 34 + j * 340, y + 92, 332, 410, .42)
im.save(OUT)
