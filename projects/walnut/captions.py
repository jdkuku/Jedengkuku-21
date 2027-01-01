# python3 captions.py <out.ass> [end seconds]: the wide captions of ../kotse/captions_long.py for this film. Numbers are written as figures: a word without a written form (d == '') lends its time to the one before it.
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); W = []
for x in json.load(open(D + '/web/timing.json', encoding='utf8'))['words']:
    if x.get('d', x['w']).startswith('(') and W: W[-1]['w'] += ','
    if x.get('d', x['w']): W.append({'w': x.get('d', x['w']).replace('(', '').replace(')', ''), 's': x['s'], 'e': x['e']})
    elif W: W[-1]['e'] = x['e']
src = open(D + '/../kotse/captions_long.py', encoding='utf8').read(); i = src.index('W = json.load('); j = src.index('; lim = ', i); src = src[:i] + 'W = W_' + src[j:]
src = src.replace("P = {", "P = {'uss', 'commander', 'eugene', 'billy', 'war', 'battle', 'gato-class', 'supply', 'railroad', 'ilang', 'walong', 'ilalim', 'gilid', 'pagitan', 'maliit', 'noong', 'taong', 'july', 'halos', 'buong', 'agad', 'biglang', 'bakanteng', 'scuttling', 'water', 'enemy', 'lookout', 'occupied', 'mail', 'hanggang', 'sariling', 'mahinang', 'bakal', 'malaking', 'napakalaking', 'mataas', 'madilim', 'pinaka-hindi', ", 1)
src = src.replace("com(y['w']) else '')", "com(y['w']) and cl(y['w'])[-1] not in ':\u2014' else '')", 1)
exec(compile(src, 'captions_long.py', 'exec'), {'__file__': D + '/x.py', '__name__': 'x', 'W_': W})
