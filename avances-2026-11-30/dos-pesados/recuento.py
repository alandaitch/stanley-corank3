import os, sys, pickle, itertools
from collections import Counter
from dos_pesados import tablero_dos, corre
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'punto-arriba')))
from tablero_arriba import todas_las_rectas
BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
c10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))
tot = Counter()
for m in range(4, 11):
    cnt = Counter()
    for big in c10[m]:
        L = todas_las_rectas(m, big)
        for v1, v2 in itertools.combinations(range(m), 2):
            k, u0, holes, nu, L0 = tablero_dos(m, L, v1, v2)
            if k < 1 or len(L0) == m: continue
            ok, razon = corre(k, u0, holes, nu)
            clave = ('u0=0' if u0 == 0 else 'u0>=1', 'ok' if ok else 'falla')
            cnt[clave] += 1; tot[clave] += 1
    print('m', m, dict(sorted(cnt.items())), flush=True)
print('TOTAL', dict(sorted(tot.items())))
