"""r puntos pesados colineales (H_0 ⊆ L_0, r >= 2) via Teorema MT: D en el tablero multitorre. Catalogo m <= 10."""
import os, sys, pickle, itertools
from collections import Counter
from dos_pesados import saltos, inyeccion, corre
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'punto-arriba')))
from tablero_arriba import todas_las_rectas
from control_teorema_od import nu_from_ms
AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, '..', '..'))
c10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))
for m in range(5, 11):
    cnt = Counter()
    for big in c10[m]:
        L = todas_las_rectas(m, big)
        for L0 in L:
            if len(L0) < 3 or len(L0) == m: continue
            ext = set(range(m)) - set(L0); k = len(ext)
            for r in range(2, len(L0) + 1):
                for H0 in itertools.combinations(L0, r):
                    M = []
                    for v in H0: M += saltos(L, v, L0, ext)
                    holes = inyeccion(M, k)
                    ms = [len(R) - 1 for R in L if not (set(R) & set(H0)) and tuple(R) != tuple(L0)]
                    ok, razon = corre(k, len(L0) - r, holes, nu_from_ms(ms))
                    cnt[(r, len(L0) - r == 0, ok)] += 1
    res = {}
    for (r, todo, ok), c in cnt.items():
        res.setdefault((r, 'u0=0' if todo else 'u0>=1'), [0, 0])[0 if ok else 1] += c
    print('m', m, {k: f'{v[0]} ok / {v[1]} falla' for k, v in sorted(res.items())}, flush=True)
