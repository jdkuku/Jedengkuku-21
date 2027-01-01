#!/usr/bin/env python3
"""lite.py <built kit> <examples dir> <out.zip>: the small ZIP for AIs without a terminal and for a phone: skill, guides, the two small films, the helper code they import, pictures. No sounds, no textures, no whole films."""
import sys, zipfile
from pathlib import Path
K, X, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); R = 'toon-short-kit-lite/'
if OUT.exists(): sys.exit(f'{OUT} exists')
L = [*'SKILL.md README.md BASAHIN.html PROMPT.txt LICENSES.md AGENTS.md CLAUDE.md GEMINI.md kit.py films/README.md'.split(), *[p.relative_to(K).as_posix() for d in ('docs', 'tools/blank', 'tools/blank_karton') for p in (K / d).glob('*') if p.is_file()]]
for f in ('karton_template', 'template'): L += [p.relative_to(K).as_posix() for p in (K / 'films' / f).rglob('*') if p.is_file() and 'out' not in p.parts]
L += ['karton/web/' + n for n in ('all.js', 'lagay.js', 'bigkas.js', 'gamit5.js', 'panahon.js', 'kt_cast.js', 'kt_pisika.js', 'kt_lakad.js', 'kt_braso.js', 'kt_dala.js', 'story.js')] + ['worlds/baybayin/web/lahat.js', 'sounds/SOUNDS.md']
NOTE = '''# This is the small version

It holds the skill, the guides, two small films and the helper code, so that an AI without a terminal can write the script, storyboard, shots (`k1.js`), sound cues and headline. **It cannot render.** The pictures are made with the full kit (`toon-short-kit-v2.zip`) on a computer, or by an AI with a terminal.

Start with `SKILL.md`, then `docs/KARTON.md`, then `films/karton_template/web/k1.js`. Pictures with names: `examples/`.
'''
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    z.writestr(R + 'BASAHIN_MUNA.md', NOTE)
    for n in L:
        if (K / n).exists(): z.write(K / n, R + n)
        else: print('not there:', n)
    for p in sorted(X.rglob('*.jpg')):  # pictures with names, an AI can look at them
        z.write(p, R + 'examples/' + p.relative_to(X).as_posix())
print(OUT, round(OUT.stat().st_size / 1e6, 1), 'MB')
