"""Barrido: para cada espacio y cada punto p, intenta el pegado con las seis
secciones de Gamma_Q (teorema A, primera cadena al final). Registra fallas."""
import random
import sys
from geometria import espacio, grilla, triangular, pg, quitar_punto, es_colineal
from teoA import gamma
from pegado import buscar_pegado

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
casos = []
for m in range(4, 9):
    for n in range(m, 10):
        casos.append(("grilla%dx%d" % (m, n), espacio(grilla(m, n))))
for m in range(5, 11):
    casos.append(("tri%d" % m, espacio(triangular(m))))
for q in (5, 7):
    full = pg(q)
    for t in range(6):
        pts = random.sample(full, len(full) - random.randint(0, len(full) // 2))
        casos.append(("PG%d-sub%d" % (q, t), espacio(pts, q)))
for t in range(40):
    m = random.randint(6, 9)
    pts = random.sample(grilla(m, m), random.randint(m * m // 2, m * m))
    casos.append(("azar%d" % t, espacio(pts)))

tot = fal = 0
for nom, (Wn, L) in casos:
    vistos = set()
    for p in range(Wn):
        W, LQ, rayos = quitar_punto(Wn, L, p)
        if es_colineal(W, LQ):
            continue
        firma = tuple(sorted(len(x) for x in rayos))
        tot += 1
        G, d, cad, P = gamma(W, LQ)
        r = buscar_pegado(G, W, [len(x) for x in rayos])
        if r is None:
            fal += 1
            larg = sorted((len(x) for x in rayos), reverse=True)
            print("SIN PEGADO", nom, "p=%d W=%d K=%d rayos=%s" % (p, W, d["K"], larg[:6]),
                  "R=%s" % d["R"][1:8], flush=True)
print("pares (espacio, p):", tot, "sin pegado:", fal)
