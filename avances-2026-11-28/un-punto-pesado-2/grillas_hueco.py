"""Grillas del hueco: fallan (*) y no caben en torres ni en puentes simples (anchos > 2m).

Busca un certificado del teorema TL (puentes largos) y lo verifica contra h.
Uso: python3 grillas_hueco.py m1xn1,m2xn2,... [segundos] [amax] [smax]
amax y smax restringen los puentes (a <= amax, s <= smax) para achicar el programa.
"""
import sys
import time

import grandes as G
import nucleo as K
import puentes_largos as PL
from cobertura import cond_101p_general

for par in sys.argv[1].split(","):
    mm, nn = map(int, par.split("x"))
    m, R = G.grilla(mm, nn, [(1, 0, 0)])
    p = mm * nn
    r, e = K.perfil(m, R, p)
    et = [len(L) for L in R if p not in L]
    t0 = time.time()
    amax = int(sys.argv[3]) if len(sys.argv) > 3 else None
    smax = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    s = PL.buscar(r, et, [tuple(sorted(r))], tiempo=int(sys.argv[2]) if len(sys.argv) > 2 else 1200, smax=smax, amax=amax)
    t1 = time.time()
    v = (PL.verificar(m, R, p, *s) if m <= int(__import__('os').environ.get('TOPE_VERIF', '280')) else "sin verificar (mas de 280 puntos)") if s else None
    print("grilla%dx%d" % (mm, nn), "puntos", m, "(*)", cond_101p_general(r, e), "max exterior", max(e),
          "TL", s is not None, "estado", PL.ESTADO[0], "verificacion", v, "puentes", [k[1] for k in (s[1] if s else {}) if k[0] == "z"],
          "seg", round(t1 - t0, 1), round(time.time() - t1, 1), flush=True)
