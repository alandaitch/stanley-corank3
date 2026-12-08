# Resumen del barrido del Teorema I (teoI.jsonl).
import json, sys
from collections import Counter
F = sys.argv[1] if len(sys.argv) > 1 else 'teoI.jsonl'
recs = [json.loads(l) for l in open(F)]
c = Counter()
wcat = Counter()
nm = Counter()
mono_types = Counter()
nid = nmon = 0
for r in recs:
    c['configs'] += 1
    c['rama ' + r['branch'][:2]] += 1
    if r['ew']: c['ew=1'] += 1
    if r['ord']: c['respaldo ordenado'] += 1
    if r['corol']: c['cumple corolario'] += 1
    else: c['solo forma fina'] += 1
    if r['V'] > 0: c['V>=1'] += 1
    if r['n'] % 2 == 0: c['n par'] += 1
    else: c['n impar'] += 1
    c['origen ' + r['origin'].split(':')[0]] += 1
    nm[(r['n'], r['m'])] += 1
    for t, k in r['mono']:
        mono_types[str(tuple(t)) if isinstance(t, list) else t] += k
    for (wa, ok, sz) in r['ideals']:
        w, a = wa
        nid += 1; nmon += sz
        if w == a: wcat['w=a'] += 1
        elif w < 2 * a: wcat['a<w<2a'] += 1
        elif w <= 3 * a: wcat['2a<=w<=3a'] += 1
        else: wcat['w>3a'] += 1
print('ideales', nid, 'monomios', nmon)
print(dict(c))
print('pesos', dict(wcat))
print('n rango', min(k[0] for k in nm), max(k[0] for k in nm), 'm rango', min(k[1] for k in nm), max(k[1] for k in nm))
print('tipos de rectas monocromas (suma)', dict(mono_types))
print('max C', max(r['C'] for r in recs), 'max V3', max(r['V3'] for r in recs), 'max K-C', max(r['K'] - r['C'] for r in recs))
print('K = C exacto', sum(1 for r in recs if r['K'] == r['C']))
