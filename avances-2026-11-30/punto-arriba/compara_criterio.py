"""Compara la cobertura del criterio cerrado OD (sin simular D) en los tableros MT y TA (filas llenas k')."""
import os, sys, pickle
from collections import Counter
from tablero_arriba import todas_las_rectas  # carga la ruta
from control_teorema_od import check_criterio_OD
from tablero_arriba import todas_las_rectas, tablero_MT, tablero_arriba
BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
c10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))
for m in range(6, 11):
    cnt = Counter()
    for big in c10[m]:
        L = todas_las_rectas(m, big)
        for p in range(m):
            k, r, holes, nu = tablero_MT(m, L, p)
            mt = None
            if len(nu) > 1 and max(nu) > 0 and k >= 2:
                try: mt = check_criterio_OD(k, r, holes, nu)['ok_od']
                except Exception as e: mt = 'err'
            ta = None
            cands = [x for x in L if p not in x and len(x) < m - 1]
            if cands:
                K = max(len(x) for x in cands)
                L0 = [x for x in cands if len(x) == K][0]
                kp, r2, h2, nu2 = tablero_arriba(m, L, p, L0)
                if len(nu2) > 1 and max(nu2) > 0 and kp >= 2:
                    try: ta = check_criterio_OD(kp, r2, h2, nu2)['ok_od']
                    except Exception as e: ta = 'err'
            cnt[(mt, ta)] += 1
    print('m', m, dict(cnt), flush=True)
