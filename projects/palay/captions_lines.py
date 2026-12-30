# python3 captions_lines.py <out.json>: the caption lines for Remotion (src/Captions.tsx), from the word times of the voice.
# The line breaking is the one of ../kotse/captions_long.py: one line of up to 7 words, never broken after a small linking word.
import json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); src = open(D + '/../kotse/captions_long.py', encoding='utf8').read().split("ts = lambda t:")[0]
src = src.replace("open(D + '/web/timing.json')", "open(T_)").replace("P = {", "P = {'mang', 'kasi', 'dahil', 'bago', 'mula', 'ganoon', 'sariling', 'buong', ", 1)
g = {'__file__': D + '/x.py', 'T_': D + '/web/timing.json'}; sys_argv, sys.argv = sys.argv, ['x', 'x']; exec(src, g); sys.argv = sys_argv
L, ln, out = g['L'], g['ln'], []
for k, s in enumerate(L):
    nx = L[k + 1][0]['s'] if k + 1 < len(L) else 1e9; stop = s[-1]['e'] + .12; stop = nx if nx - stop < .45 else stop
    out.append({'end': round(stop, 3), 'words': [{'text': t, 'start': w['s']} for t, w in zip(ln(s), s)]})
json.dump(out, open(sys.argv[1], 'w', encoding='utf8'), ensure_ascii=False, indent=0); print(len(out), 'lines'); print(' | '.join(' '.join(w['text'] for w in l['words']) for l in out))
