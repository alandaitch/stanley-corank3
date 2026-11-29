"""Control del Corolario 27: cadena forzada con el presupuesto de la primera ronda.

Para cada espacio de las familias construidas y cada q: si valen (R2) y el presupuesto del Lema 25
para el resto, D' debe terminar en el resto y deben valer (D) y (E) con la torre mixta de umbral q + 1.
En espacios de hasta 60 puntos arma el ideal y lo verifica contra h.
Uso: python3 control_corolario27.py gmax
"""
import sys
from collections import Counter

import rayos as R
import mixto as M
import forzada as F
import hueco_td as HT

gmax = int(sys.argv[1])
c = Counter()
for g in (7, 11, 13, 17, 19):
    if g > gmax:
        break
    for s in range(3, g - 2):
        for c2 in range(0, (g - s) // 2 + 1):
            for c1 in range(max(c2, 2), g - s - c2 + 1):
                m, rectas = HT.construir(g, s, c1, c2)
                rayos = [len(L) - 1 for L in rectas if 0 in L]
                exts = [len(L) for L in rectas if 0 not in L]
                if max(rayos) < max(exts):
                    continue
                for q in range(1, max(exts) - 2):
                    if not F.hipotesis_ronda1(rayos, exts, q):
                        continue
                    res = F.construir(rayos, exts, q)
                    assert res is not None, ("Corolario 27: D' no termina", g, s, c1, c2, q)
                    chs, K, k, T = res
                    ch = chs[0]
                    lam = [(1 + sum(1 for lab in ch if lab >= x)) if ch[0] >= x else 1 for x in range(1, k + 1)]
                    assert M.condiciones(M.torre_mixta(T, (), q + 1), lam, k), ("Corolario 27: fallan (D) o (E)", g, s, c1, c2, q)
                    c["casos con hipotesis"] += 1
                    if not F.hipotesis(rayos, exts, q):
                        c["de esos, sin (R3)"] += 1
                    if m <= 60 and q <= 3 and c["ideales verificados (a = 1, 2)"] < 80:
                        assert F.probar(rectas, m, 0, q) is True
                        c["ideales verificados (a = 1, 2)"] += 2
    print("g <= %d | %s" % (g, dict(sorted(c.items()))), flush=True)
