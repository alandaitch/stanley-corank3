"""Control del pegado (15): construye ideales para N con un punto de peso a
y los compara con el vector h calculado por definicion."""
import random
import sys
from geometria import espacio, grilla, triangular, pg, quitar_punto, es_colineal
from teoA import gamma
from pegado import buscar_pegado, construir_N
from verificador import control_completo, hvec_por_rectas, hvec_fuerza_bruta

random.seed(2)
casos = []
for m in range(3, 6):
    for n in range(m, 6):
        casos.append(("grilla%dx%d" % (m, n), espacio(grilla(m, n))))
casos.append(("tri5", espacio(triangular(5))))
casos.append(("PG3", espacio(pg(3), 3)))
for t in range(15):
    pts = random.sample(grilla(5, 5), random.randint(6, 14))
    casos.append(("azar%d" % t, espacio(pts)))
fallas = sin = total = 0
for nom, (Wn, L) in casos:
    for p in range(Wn):
        W, LQ, rayos = quitar_punto(Wn, L, p)
        if es_colineal(W, LQ):
            continue
        G, d, cad, P = gamma(W, LQ)
        r = buscar_pegado(G, W, [len(x) for x in rayos])
        if r is None:
            sin += 1
            continue
        perm, orden = r
        for a in (1, 2, 3, 5):
            pesos = [1] * Wn
            pesos[p] = a
            H = hvec_por_rectas(pesos, L)
            if Wn + a <= 15 and a <= 3:
                assert H == hvec_fuerza_bruta(pesos, L)
            I = construir_N(G, W, perm, orden, a)
            ok, info = control_completo(I, H)
            total += 1
            if not ok:
                fallas += 1
                print("FALLA", nom, p, a, info)
print("ideales controlados:", total, "fallas:", fallas, "sin pegado:", sin)
sys.exit(1 if fallas else 0)
