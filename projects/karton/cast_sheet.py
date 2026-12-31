#!/usr/bin/env python3
"""cast_sheet.py <frames dir from mode=sheet, 1080 wide> <out.png>: the nine people, each at their own work (needs Pillow)"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
SRC, OUT = sys.argv[1:3]; F = os.path.dirname(os.path.abspath(__file__)) + '/../bote/web/LilitaOne.ttf'; f = lambda s: ImageFont.truetype(F, s); INK = '#211A26'
C = [('MANG ISKO', 'Tanod', 'kayumanggi', 'pumipito at humaharang', '#cf9160', '#2458b8'), ('ALING CHARING', 'Tindera', 'skintone', 'iniingatan ang mga itlog', '#fbd3a6', '#d43d7a'), ('KUYA DODONG', 'Karpintero', 'brown', 'pasan ang hollow block', '#8f5a34', '#e0601a'), ('MANG TASYO', 'Magsasaka', 'brown', 'iniaangat ang salakot', '#8f5a34', '#2f8077'),
     ('LOLO AMBOY', 'Lolo ng kanto', 'puti', 'galit, violet, may tungkod', '#fffaf0', '#7a4bb8'), ('JUNJUN', 'Estudyante', 'kayumanggi', 'tumatakbo, naka-100', '#cf9160', '#c5282a'), ('NARS LUZ', 'Nars', 'puti', 'nagmamadaling sumaklolo', '#fffaf0', '#2f9a84'), ('MANG BERTO', 'Panadero', 'skintone', 'buhat ang mainit na pandesal', '#fbd3a6', '#b8762a'), ('MANG KANOR', 'Tsuper', 'skintone', 'may-ari ng jeepney', '#fbd3a6', '#6b4a2c')]
W, TW, TH, M, Y0 = 2504, 800, 1000, 26, 170; H = Y0 + 3 * (TH + M) + 10; im = Image.new('RGB', (W, H), '#fff1d2'); d = ImageDraw.Draw(im); d.text((W / 2, 84), 'MGA BAGONG TAUHAN', font=f(112), fill='#ffd43b', stroke_width=13, stroke_fill=INK, anchor='mm')
for i, (n, r, s, a, sc, col) in enumerate(C):
    x, y = M + i % 3 * (TW + M), Y0 + i // 3 * (TH + M); p = Image.open(f'{SRC}/f{i:04d}.jpg').convert('RGB'); k = p.width / TW; h = TH * k; cy = .60 * p.height; p = p.crop((0, round(cy - h * .47), p.width, round(cy + h * .53))).resize((TW, TH), Image.LANCZOS); m = Image.new('L', (TW, TH), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, TW - 1, TH - 1), 36, fill=255); q = ImageDraw.Draw(p)
    q.rectangle((0, TH - 122, TW, TH), fill=col); q.line((0, TH - 122, TW, TH - 122), fill=INK, width=8); q.text((28, TH - 80), n, font=f(58), fill='white', stroke_width=6, stroke_fill=INK, anchor='lm'); q.text((28, TH - 30), f'{r}: {a}', font=f(33), fill='#fff6e0', stroke_width=3, stroke_fill=INK, anchor='lm'); q.ellipse((TW - 92, 22, TW - 24, 90), fill=sc, outline=INK, width=7); q.text((TW - 106, 56), s, font=f(38), fill='white', stroke_width=6, stroke_fill=INK, anchor='rm')
    im.paste(p, (x, y), m); d.rounded_rectangle((x, y, x + TW - 1, y + TH - 1), 36, outline=INK, width=9)
im.save(OUT)
