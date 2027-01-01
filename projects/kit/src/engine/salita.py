"""The words of a film as the captions show them. script.txt may hold [spoken words|written form], for example [nineteen forty-five|1945]: the voice is matched to the spoken words, the caption shows the written form for the whole time."""
import json


def load(p):
    W = []
    for x in json.load(open(p, encoding='utf-8'))['words']:
        d = x.get('d', x['w'])
        if d.startswith('(') and W: W[-1]['w'] += ','
        if d: W.append({'w': d.replace('(', '').replace(')', ''), 's': x['s'], 'e': x['e']})
        elif W: W[-1]['e'] = x['e']
    return W
