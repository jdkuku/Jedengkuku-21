# python3 captions_long.py <out.ass> [end seconds]: 16:9 captions, one line of up to 7 words low in the picture, the spoken word in yellow
import json, re, os, sys
D = os.path.dirname(os.path.abspath(__file__)); W = json.load(open(D + '/web/timing.json'))['words']; lim = float(sys.argv[2]) if len(sys.argv) > 2 else 1e9
cl = lambda s: re.sub(r'["\u201c\u201d]', '', s).rstrip('.,;') if not s.endswith(('\u2026', '...')) else re.sub(r'["\u201c\u201d]', '', s)
end = lambda s: bool(re.search(r'[.!?\u2026]["\u201d)]?$', s)); com = lambda s: bool(re.search(r'[,;:\u2014]["\u201d)]?$', s)); base = lambda s: re.sub(r"[^a-z'-]", '', s.lower())
P = {'michael', 'waiting', 'daang', 'tatlumpung', 'mismong', 'bago', 'hintaying', 'siyentipikong', 'kailan', 'mula', 'kay', 'nang', 'walang', 'saradong', 'lang', 'hindi', 'pa', 'ba', 'ang', 'ng', 'sa', 'si', 'ni', 'na', 'at', 'ay', 'nang', 'may', 'mga', 'o', 'kay', 'kung', 'kapag', 'isang', 'mang', 'aling', 'lola', 'hindi', 'mas', 'walang', 'nasa', 'para', 'dahil', 'lumang', 'mahigit', 'kumpara', 'kalahati', 'libong', 'bagong', 'dalawang', 'iyon'}; C2 = {'lang', 'mo', 'na', 'pa', 'nga', 'rin', 'din', 'daw', 'raw', 'pala', 'siya', 'niya', 'nito', 'ito', 'naman', 'ulit'}  # words that do not end / do not start a line
ln = lambda g: [cl(y['w']) + (',' if k < len(g) - 1 and com(y['w']) else '') for k, y in enumerate(g)]  # commas stay inside a line
S, s = [], []
for x in W:
    s.append(x)
    if end(x['w']): S.append(s); s = []
if s: S.append(s)
L = []
for s in S:  # split a sentence into even lines: fewest lines, breaks after commas, never after a small linking word
    n = len(s); best = [(0, None)] + [(1e9, None)] * n
    for j in range(1, n + 1):
        for i in range(max(0, j - 7), j):
            t = ' '.join(cl(x['w']) for x in s[i:j])
            if len(t) > 36: continue
            c = 1.0 + (6 if j < n and base(s[j - 1]['w']) in P else 0) + (3 if i and base(s[i]['w']) in C2 and not com(s[i - 1]['w']) else 0) + (2.2 if j - i == 1 and n > 1 else .9 if j - i == 2 and n > 2 else 0) - (.9 if j < n and com(s[j - 1]['w']) else 0) - (.8 if j < n and s[j]['s'] - s[j - 1]['e'] > .22 else 0) + .02 * (len(t) - 24) ** 2 / 24 + sum(.9 for x in s[i:j - 1] if com(x['w']))
            if best[i][0] + c < best[j][0]: best[j] = (best[i][0] + c, i)
    k, cut = n, []
    while k: cut.append((best[k][1], k)); k = best[k][1]
    L += [s[a:b] for a, b in reversed(cut)]
ts = lambda t: f'{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}'
H = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: W,Lilita One,78,&H00FFFFFF,&H00FFFFFF,&H00100C0C,&H78000000,0,0,0,0,100,100,1,0,1,7,3,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
E = []
for k, g in enumerate(L):
    nx = L[k + 1][0]['s'] if k + 1 < len(L) else 1e9; stop = g[-1]['e'] + .12; stop = nx if nx - stop < .45 else stop
    for i, x in enumerate(g):
        a = x['s']; b = g[i + 1]['s'] if i + 1 < len(g) else stop
        if a >= lim or round(b, 2) <= round(a, 2): continue
        t = ' '.join(('{\\c&H3FD8FF&}' + y + '{\\c&HFFFFFF&}') if j == i else y for j, y in enumerate(ln(g)))
        E.append(f"Dialogue: 0,{ts(a)},{ts(min(b, lim))},W,,0,0,0,,{{\\pos(960,968)" + ('\\fscx90\\fscy90\\t(0,70,\\fscx100\\fscy100)' if i == 0 else '') + '}' + t)
open(sys.argv[1], 'w', encoding='utf8').write(H + '\n'.join(E) + '\n'); T = [' '.join(ln(g)) for g in L if g[0]['s'] < lim]
print(len(T), 'lines; longest', max(T, key=len), len(max(T, key=len))); print(' | '.join(T))
