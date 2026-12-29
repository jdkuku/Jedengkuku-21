#!/usr/bin/env python3
"""estimate.py: a stand-in web/timing.json for a script that has not been recorded yet.
Word lengths and pauses are measured from an earlier long film by the same narrator (../palayok), so the scenes can be built
before the voice arrives. Every gesture hangs on a word, so the real timing simply replaces this file."""
import json, re, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); P = H + '/../palayok'
nz = lambda s: re.sub(r"[^a-z']", '', s.lower()); syl = lambda s: max(1, len(re.findall(r'[aeiou]+', nz(s))))
def toks(p):  # (word, what follows it): 0 nothing, 1 comma, 2 ellipsis, 3 sentence end, 4 end of line, 5 end of chapter
    o = []; T = open(p, encoding='utf8').read().strip().split('\n')
    for i, l in enumerate(T):
        w = l.split()
        for j, x in enumerate(w):
            last = j == len(w) - 1; e = re.sub(r'["\u201d\u201c)]+$', '', x)
            o.append((x, (5 if i + 1 < len(T) and not T[i + 1].strip() else 4) if last else 2 if e.endswith(('\u2026', '...')) else 3 if e[-1] in '.!?' else 1 if e[-1] in ',;:' else 0))
    return o
ref = json.load(open(P + '/web/timing.json'))['words']; A = toks(P + '/script.txt'); assert len(A) == len(ref), (len(A), len(ref))
X = np.array([[1, syl(w), len(nz(w)), k == 0] for w, k in A], float); y = np.array([r['e'] - r['s'] for r in ref]); C, *_ = np.linalg.lstsq(X, y, rcond=None)
gap = {k: float(np.median([ref[i + 1]['s'] - ref[i]['e'] for i in range(len(ref) - 1) if A[i][1] == k] or [0])) for k in range(6)}
print('word =', C.round(3), ' pauses', {k: round(v, 2) for k, v in gap.items()})
t, W = .10, []
for w, k in toks(H + '/script.txt'):
    d = max(.10, float(np.dot(C, [1, syl(w), len(nz(w)), k == 0]))); W.append({'w': w, 's': round(t, 3), 'e': round(t + d, 3)}); t += d + gap[k]
n = int((t + 1.2) * 30); env = np.zeros(n + 2)
for x in W:
    a, b, m = x['s'], x['e'], syl(x['w'])
    for f in range(int(a * 30), int(b * 30) + 1): env[f] = max(env[f], .25 + .65 * abs(np.sin(np.pi * m * (f / 30 - a) / (b - a))))
json.dump({'words': W, 'env': [round(float(v), 3) for v in env], 'dur': round(t + .6, 3), 'estimate': True}, open(H + '/web/timing.json', 'w'), ensure_ascii=False); print(len(W), 'words', round(t, 1), 's')
