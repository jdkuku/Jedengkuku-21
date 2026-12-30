#!/usr/bin/env python3
"""cast_sheet.py <frames dir from mode=sheet, 1080 wide> <out.png>: both men in front of their gates, three faces each (needs Pillow)"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
SRC, OUT = sys.argv[1:3]; F = os.path.dirname(os.path.abspath(__file__)) + '/../bote/web/LilitaOne.ttf'; f = lambda s: ImageFont.truetype(F, s); INK = '#1b1413'
C = [('MANG CELSO', 'Matandang kantero, kalmado. May maso, salamin at sumbrerong naiaangat', '#35558c'), ('DANTE', 'Mayabang na kapitbahay. Patag ang buhok at pintuan, violet kapag galit', '#c22a62')]
W, H = 1080, 1920; im = Image.new('RGB', (W, H), '#fff1d2'); d = ImageDraw.Draw(im); d.text((W / 2, 66), 'BATO: CAST SHEET', font=f(84), fill='white', stroke_width=10, stroke_fill=INK, anchor='mm')
def put(p, x, y, w, h, cy):
    a = Image.open(p).convert('RGB'); k = a.width / w; hh = h * k; a = a.crop((0, round(cy * a.height - hh / 2), a.width, round(cy * a.height + hh / 2))).resize((w, h), Image.LANCZOS); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=255); im.paste(a, (x, y), m); d.rounded_rectangle((x - 1, y - 1, x + w, y + h), 23, outline=INK, width=6)
for i, (n, r, c) in enumerate(C):
    y = 130 + i * 895; d.rounded_rectangle((14, y, W - 14, y + 880), 30, fill=c, outline=INK, width=6); d.text((40, y + 50), n, font=f(72), fill='white', stroke_width=7, stroke_fill=INK, anchor='lm'); d.text((40, y + 106), r, font=f(31), fill='white', stroke_width=4, stroke_fill=INK, anchor='lm')
    put(f'{SRC}/f{i * 4:04d}.jpg', 34, y + 138, 694, 720, .50)
    for j in range(3): put(f'{SRC}/f{i * 4 + 1 + j:04d}.jpg', 746, y + 138 + j * 242, 300, 236, .485 if i == 0 else .48)
im.save(OUT)
