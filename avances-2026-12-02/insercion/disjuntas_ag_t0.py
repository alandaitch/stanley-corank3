# Control del verificador: tablas d8 y una, núcleo de G1, y controles negativos.
import json, os, random
from disjuntas_ag_lib import config, check, check_sym, ins

here = os.path.dirname(os.path.abspath(__file__))
_, pos = config(2, 0)
d = json.load(open(os.path.join(here, 'filas_d8_na.json')))
bad = 0
for f in d['filas']:
    om = [pos(*u) for u in f['omega']]
    if check_sym(f['sigma'], om, pos) is not None:
        bad += 1
print('d8: filas', len(d['filas']), 'fallas simbolicas', bad)
d = json.load(open(os.path.join(here, 'filas_d8_f.json')))
bad = sum(check_sym(f['sigma'], [pos(*u) for u in f['omega']], pos) is not None for f in d['filas'])
print('d8 solo (F): filas que fallan con (NA):', bad)
# Núcleo de G1: p=0,q=1 (A=01), r=2,s=3; sigma=(p,q,r,s), omega=(ps,qs,A,qr,pr)
_, pos1 = config(1, 0)
sig = [0, 1, 2, 3]
om = [(0, 3), (1, 3), ('A', 0), (1, 2), (0, 2)]
print('G1 nucleo:', check_sym(sig, om, pos1))
# Prueba numérica de check contra check_sym con pesos al azar en la cámara
_, posd = config(2, 0)
cnt = 0
for f in json.load(open(os.path.join(here, 'filas_d8_na.json')))['filas'][:50]:
    om = [posd(*u) for u in f['omega']]
    for _ in range(20):
        w = sorted([random.randint(0, 9) for _ in range(7)], reverse=True)
        a = {f['sigma'][0]: random.randint(0, 99)}
        for x, v in zip(f['sigma'][1:], w):
            a[x] = v
        if check(f['sigma'], om, posd, a) is not None:
            cnt += 1
print('d8 numerico, fallas:', cnt)
