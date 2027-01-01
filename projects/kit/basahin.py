#!/usr/bin/env python3
"""basahin.py <README.md> <examples dir> <out.html>: one page for a phone: the README and the pictures, all inside the file (phones open .html, seldom .md)."""
import base64, html, io, re, sys
from pathlib import Path
from PIL import Image
T, X, OUT = Path(sys.argv[1]).read_text('utf-8'), Path(sys.argv[2]), Path(sys.argv[3])


def inl(s):
    s = html.escape(s, quote=False); s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s); s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s); s = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<i>\1</i>', s); return re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', s)


O, L, i = [], T.splitlines(), 0
while i < len(L):
    l = L[i]
    if l.startswith('```'):
        j = i + 1
        while not L[j].startswith('```'): j += 1
        O.append('<pre>' + html.escape('\n'.join(L[i + 1:j])) + '</pre>'); i = j + 1; continue
    if l.startswith('|'):
        R = []
        while i < len(L) and L[i].startswith('|'): R.append([c.strip() for c in L[i].strip().strip('|').split('|')]); i += 1
        O.append('<dl>' + ''.join(f'<dt>{inl(a)}</dt><dd>{inl(b)}</dd>' for a, b in R[2:]) + '</dl>'); continue
    m = re.match(r'(#+) (.*)', l)
    if m: O.append(f'<h{len(m[1])}>{inl(m[2])}</h{len(m[1])}>'); i += 1; continue
    m = re.match(r'(- |\d+\. )', l)
    if m:
        k = 'ol' if m[1][0].isdigit() else 'ul'; R = []
        while i < len(L) and re.match(r'(- |\d+\. )', L[i]): R.append('<li>' + inl(re.sub(r'^(- |\d+\. )', '', L[i])) + '</li>'); i += 1
        O.append(f'<{k}>' + ''.join(R) + f'</{k}>'); continue
    if l.strip(): O.append('<p>' + inl(l) + '</p>')
    i += 1
N = [('karton/tauhan_kalye', 'Mga tauhan sa kalye'), ('karton/tauhan_abenida', 'Mga tauhan sa abenida'), ('karton/tauhan_baybayin', 'Mga tauhan sa baybayin'), ('karton/mukha', 'Mga mukha'), ('karton/sumbrero_buhok', 'Sumbrero, buhok, bigote, balbas'), ('karton/kilos', 'Mga kilos'), ('karton/anggulo', 'Bawat anggulo'), ('karton/lakad_at_takbo', 'Lakad at takbo'), ('cast', 'Dating style: mga tauhan')]; G = []
for n, t in N:
    p = X / (n + '.jpg')
    if not p.exists(): print('no picture', n); continue
    im = Image.open(p).convert('RGB'); im.thumbnail((900, 2400)); b = io.BytesIO(); im.save(b, 'JPEG', quality=72, optimize=True); G.append(f'<figure><figcaption>{t}</figcaption><img loading="lazy" alt="{t}" src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"></figure>')
OUT.write_text('<!DOCTYPE html><html lang="tl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Toon Short Kit v2</title><style>body{margin:0 auto;max-width:720px;padding:20px 18px 60px;font:17px/1.55 system-ui,sans-serif;color:#2a1c33;background:#fff6e4}h1{font-size:28px;line-height:1.2}h2{margin-top:36px;font-size:21px;border-top:3px solid #2a1c33;padding-top:14px}code{background:#f2dfbd;padding:1px 5px;border-radius:5px;font-size:.9em;overflow-wrap:anywhere}pre{background:#2a1c33;color:#fff6e4;padding:14px;border-radius:10px;overflow-x:auto;font-size:13px;line-height:1.5}dt{font-weight:700;margin-top:12px}dd{margin:2px 0 0}li{margin:6px 0}a{color:#8a2be2}figure{margin:26px 0}figcaption{font-weight:700;margin-bottom:8px}img{width:100%;border-radius:10px;display:block}</style>' + '\n'.join(O) + '<h2>Mga larawan</h2>' + ''.join(G) + '</html>', 'utf-8'); print(OUT, round(OUT.stat().st_size / 1e6, 1), 'MB')
