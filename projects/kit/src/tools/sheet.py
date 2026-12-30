#!/usr/bin/env python3
"""sheet.py <out.jpg> <pictures...> [--labels a,b,c]: one contact sheet, each picture with its frame number"""
import re, sys; from pathlib import Path; from PIL import Image, ImageDraw, ImageFont
A = sys.argv[1:]; L = None
if '--labels' in A: i = A.index('--labels'); L = A[i + 1].split(','); A = A[:i]
out, P = A[0], A[1:]; F = ImageFont.truetype(str(Path(__file__).resolve().parent.parent / 'engine/web/LilitaOne.ttf'), 26); I = [Image.open(p).convert('RGB') for p in P]; w, h = I[0].size; n = len(I)
C = min(n, (6 if h > w else 4) if n > 4 else n); W = min(w, 1920 // C); H = round(h * W / w); R = -(-n // C); S = Image.new('RGB', (C * (W + 6) + 6, R * (H + 38) + 6), '#1b1b1f'); d = ImageDraw.Draw(S)
for k, im in enumerate(I):
    x, y = 6 + k % C * (W + 6), 6 + k // C * (H + 38); S.paste(im.resize((W, H), Image.LANCZOS), (x, y)); m = re.search(r'f(\d+)', Path(P[k]).stem); d.text((x + W / 2, y + H + 16), L[k] if L and k < len(L) else f'{int(m[1])}  ({int(m[1]) / 30:.2f} s)' if m else Path(P[k]).stem, font=F, fill='white', anchor='mm')
S.save(out, quality=88)
