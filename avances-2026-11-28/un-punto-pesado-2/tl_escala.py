"""Teorema TL en grillas con anchos mayores que 2m (escala). Verifica cada certificado contra h.

Uso: python3 tl_escala.py
"""
import time

import grandes as G
import nucleo as K
import puentes_largos as PL
from cobertura import cond_101p_general

for mm, nn in [(3, 8), (3, 9), (4, 10), (5, 12), (6, 14), (7, 16)]:
    m, R = G.grilla(mm, nn, [(1, 0, 0)])
    p = mm * nn
    r, e = K.perfil(m, R, p)
    et = [len(L) for L in R if p not in L]
    t0 = time.time()
    s = PL.buscar(r, et, [tuple(sorted(r))], tiempo=900)
    t1 = time.time()
    v = PL.verificar(m, R, p, *s) if s else None
    print("grilla%dx%d" % (mm, nn), "puntos", m, "(*)", cond_101p_general(r, e), "ancho max", max(e) - 1,
          "2m", 2 * mm, "TL", PL.ESTADO[0], "verificacion", v,
          "puentes", [k[1] for k in (s[1] if s else {}) if k[0] == "z"],
          "seg", round(t1 - t0, 1), round(time.time() - t1, 1), flush=True)
