"""Grillas m x n (m <= 8, n <= 20) con 1 a 3 puntos del infinito: perfiles donde falla (*).

Clasifica por el ancho maximo pedido w* = l* - 1 frente a los dos rayos mayores consecutivos:
"torre" si w* <= g_max, "puente" si w* <= g_1 + g_2, "largo" si no.
Uso: python3 grillas_inf_escaneo.py
"""
import collections
import itertools

import grandes as G
import nucleo as K
from cobertura import cond_101p_general, es_haz

dirs = [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, -1, 0)]
vis = set()
c = collections.Counter()
largos = []
for m in range(3, 9):
    for n in range(m, 21):
        for k in range(1, 4):
            for inf in itertools.combinations(dirs, k):
                mm, R = G.grilla(m, n, inf)
                for p in range(m * n, mm):
                    r, e = K.perfil(mm, R, p)
                    if (r, e) in vis or es_haz(r, e):
                        continue
                    vis.add((r, e))
                    c["perfiles"] += 1
                    if cond_101p_general(r, e):
                        c["(*)"] += 1
                        continue
                    w = max(e) - 1
                    gs = sorted(r, reverse=True)
                    cl = "torre" if w <= gs[0] else ("puente" if w <= gs[0] + gs[1] else "largo")
                    c["falla (*), " + cl] += 1
                    if cl == "largo":
                        largos.append((m, n, inf, p, r, e[:4]))
print(dict(c))
for x in largos:
    print(x)


# segunda parte: teoremas T, TP y TL en los perfiles donde falla (*)
if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "ilp":
        import time
        import puentes as P
        import puentes_largos as PL
        import torres_flex as T
        d = collections.Counter()
        vis2 = set()
        for m in range(3, 9):
            for n in range(m, 21):
                for k in range(1, 4):
                    for inf in itertools.combinations(dirs, k):
                        mm, R = G.grilla(m, n, inf)
                        for p in range(m * n, mm):
                            r, e = K.perfil(mm, R, p)
                            if (r, e) in vis2 or es_haz(r, e) or cond_101p_general(r, e):
                                continue
                            vis2.add((r, e))
                            et = [len(L) for L in R if p not in L]
                            ords = [tuple(sorted(r)), tuple(sorted(r, reverse=True))]
                            t0 = time.time()
                            if T.buscar(r, et, ords):
                                cl = "T"
                            elif PL.buscar(r, et, ords, tiempo=300, smax=1):
                                cl = "TP"
                            elif PL.buscar(r, et, ords, tiempo=600, smax=2, amax=2):
                                cl = "TL"
                            else:
                                cl = "ninguno (" + PL.ESTADO[0] + ")"
                            d[cl] += 1
                            print(m, n, inf, p, r[:6], cl, round(time.time() - t0, 1), flush=True)
        print("ILP", dict(d))
