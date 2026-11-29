"""Junta los r*.jsonl: por objetivo, hallado, evaluaciones totales, corridas, rectas y ancho."""
import glob
import json
import os

import estres

AQUI = os.path.dirname(os.path.abspath(__file__))
T = {}
for fn in sorted(glob.glob(os.path.join(AQUI, 'r[0-9]*.jsonl'))):
    for line in open(fn):
        r = json.loads(line)
        t = T.setdefault(r['nombre'], {'ev': 0, 'corridas': 0, 'seg': 0, 'arr': None, 'mejor': None, 'n': r['n'],
                                       'archivo': None})
        t['ev'] += r['evaluados']
        t['corridas'] += 1
        t['seg'] += r['segundos']
        if r['arreglo'] and t['arr'] is None:
            t['arr'] = r['arreglo']
            t['archivo'] = os.path.basename(fn)
            t['ev_hasta'] = t['ev']
        if not r['arreglo']:
            t['mejor'] = r['mejor_dist'] if t['mejor'] is None else min(t['mejor'], r['mejor_dist'])
print('| objetivo | pesos | n | hallado | evaluaciones (total / hasta hallar) | corridas, segundos | rectas | ancho | archivo |')
print('|---|---|---|---|---|---|---|---|---|')
for nom in estres.OBJETIVOS:
    if nom not in T:
        continue
    t = T[nom]
    w = estres.OBJETIVOS[nom][2]
    if t['arr']:
        xs = [a[0] for a in t['arr']]
        ys = [a[1] for a in t['arr']]
        ancho = max(max(xs) - min(xs), max(ys) - min(ys))
        print('| %s | %s | %d | sí | %d / %d | %d, %.0f | %d | %d | %s |' % (
            nom, ','.join(map(str, w)), t['n'], t['ev'], t['ev_hasta'], t['corridas'], t['seg'], len(t['arr']), ancho,
            t['archivo']))
    else:
        print('| %s | %s | %d | no (mejor distancia %s) | %d / — | %d, %.0f | — | — | — |' % (
            nom, ','.join(map(str, w)), t['n'], t['mejor'], t['ev'], t['corridas'], t['seg']))
