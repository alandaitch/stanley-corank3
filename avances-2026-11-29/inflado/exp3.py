"""Experimento 3: pares de 8 puntos sin familia (exp1). Prueba firmas monotonas sobre T (sin teorema),
y verifica k = 1..4 contra el conteo de bases. Tambien reporta si alguna firma viene de un apice recto."""
import sys
from base import filas_dprima, ideal_pila, inflar, clausura, hilb, h_objetivo, rayos, rango2
import geom
from camino import Camino
casos = [(28, 0), (47, 7), (51, 0), (57, 1), (57, 7), (61, 3)]
m = 8
cat = geom.catalogo(m)
for gi, p in casos:
    big = cat[gi]
    rows = filas_dprima(m, big)
    G = ideal_pila(rows)
    T = sorted(x for x in G if sum(x) == m - 3)
    objs = [h_objetivo(m, big, p, a) for a in range(2, 6)]
    cam = Camino(m, big)
    fs = cam.firmas_monotonas(T)
    buenas = []
    for f in fs:
        ok = True
        for k in range(1, 5):
            T2 = [tuple(t[i] + (k if i == s else 0) for i in range(3)) for t, s in zip(T, f)]
            if hilb(clausura(T2)) != objs[k - 1]:
                ok = False
                break
        if ok:
            buenas.append(f)
    print(gi, p, "rayos", rayos(m, big, p), "rectas", sorted(len(L) for L in big), "filas", rows,
          "firmas monotonas", len(fs), "inflan k=1..4:", len(buenas), buenas[:2], flush=True)
