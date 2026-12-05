"""Fusion literal en las 298 parejas con |M| >= 3 donde falla MT.
Fusion literal = construccion F con rho = g_M - 1 - e_A(k_A) <= 0 (ninguna unidad guardada).
Cuenta cuantas parejas certifica F con rho <= 0 y cuantas necesitan rho >= 1 (umbral de a2 igual a 1)."""
import os, sys, json, pickle
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from construccion import geometria, cadenas, umbral_T, recta_por
from construccion_f import plan_F
from tablero_arriba import todas_las_rectas
BASE = os.path.normpath(os.path.join(AQUI, '..', '..'))
c10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))
dat = json.load(open(os.path.join(AQUI, "fallas_mt.json")))
c = Counter(); gms = Counter()
for (m, ig, p, q, lm) in dat['fallas']:
    if lm < 3: continue
    gms[lm - 2] += 1
    L = todas_las_rectas(m, c10[m][ig])
    rhos = []
    for v1, v2 in ((p, q), (q, p)):
        M = recta_por(L, v1, v2)
        for L0 in L:
            if v1 in L0 and tuple(L0) != M:
                geo = geometria(m, L, v1, v2, L0)
                plan = plan_F(geo)
                if plan is None: continue
                ok, ch, _ = cadenas(plan['k'], plan['r'], plan['agujeros'], geo['nu'])
                if ok and umbral_T(ch, plan['k']) <= 1: rhos.append(plan['rho'])
    c['F con rho <= 0 (fusion literal)' if any(r <= 0 for r in rhos) else ('F solo con rho >= 1' if rhos else 'sin F')] += 1
print(dict(c), 'g_M en las 298:', dict(sorted(gms.items())))
