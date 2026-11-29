"""AG(2,q) mas c puntos del infinito, q en {7, 8, 9}: que teorema cubre cada tipo de punto.

Perfiles numericos de tx_familias.py. Orden: 10.1', T, TP.
"""
import puentes as P
import torres_flex as T
from cobertura import cond_101p_general
from tx_familias import completar, perfiles

for q in (7, 8, 9):
    lin = []
    for c in range(0, q + 2):
        for tipo, rayos, ext in perfiles(q, c):
            e3 = tuple(sorted((l for l in ext if l >= 3), reverse=True))
            et = completar(rayos, ext)
            ords = [tuple(sorted(rayos)), tuple(sorted(rayos, reverse=True))]
            if cond_101p_general(tuple(sorted(rayos, reverse=True)), e3):
                st = "E"
            elif T.buscar(rayos, et, ords):
                st = "T"
            elif P.buscar(rayos, et, ords, tiempo=60):
                st = "TP"
            else:
                st = "-"
            lin.append("c=%d%s:%s" % (c, tipo[0], st))
    print("q=%d" % q, " ".join(lin), flush=True)
