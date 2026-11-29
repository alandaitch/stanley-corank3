"""Experimento 7: inflado tropical sobre el certificado D' de un espacio simple.

Para cada espacio simple S y cada punto p:
  arma el ideal de D' (solo usa los tamanos de las rectas);
  busca un apice recto con (C1) y la condicion de seccion (Corolario 3.2);
  si no hay, busca una firma monotona con Hilbert correcto para k = 1, 2, 3.
"""
import os
import random
import sys
import time
import geom_local  # noqa: F401
import geom
RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, RAIZ)
from virtual_dprima import algo_dprima  # noqa: E402
from virtual_c import rows_from_chains  # noqa: E402
from virtual_greedy import array_from_chains  # noqa: E402
from pelar import clausura, rango2
from tropical import sector, inflar, c1, en_Y, hilb
from camino import Camino, num_union, num_objetivo


def ideal_dprima(m, big):
    """Ideal de D' para el espacio simple (m, big). Devuelve el conjunto de celdas o None."""
    tam = sorted((len(L) for L in big), reverse=True)
    K = tam[0] if tam else 2
    otros = tam[1:]
    k = m - K
    J = max([t - 2 for t in otros if t >= 3], default=0)
    if J == 0:
        rows = [[1] * (m - 1 - z) for z in range(k)]
    else:
        ch = algo_dprima(K, k, otros)
        if ch is None:
            return None
        M = array_from_chains(K, k, ch, J)
        rows = rows_from_chains(m, M)
    cells = set()
    for z, row in enumerate(rows):
        W = sum(row)
        low = 0
        for c in row[:-1]:
            low += c
            for x in range(low):
                for y in range(W - low):
                    cells.add((x, y, z))
    return cells


def apice_recto(g, G, p, kmax=3):
    d = g.n - 3
    T = [x for x in G if sum(x) == d]
    Q = (1 << g.m) - 1
    hc = rango2([g.w(x) for x in g.groups(Q, p)])
    R = 2 * d + 4
    vals = [x + 0.5 for x in range(-R, R)]
    vistos = set()
    for al in vals:
        for be in vals:
            f = tuple(sector(t, al, be) for t in T)
            # la firma no decide (C1); se prueba cada apice, con poda por conteo de la seccion
            G1 = clausura(inflar(T, al, be))
            xi_h = hilb([x for x in G1 if en_Y(x, al, be)])
            if xi_h != hc:
                continue
            if c1(G, T, al, be):
                return (al, be)
    return None


def firma_monotona(g, G, p, kmax=3):
    d = g.n - 3
    T = sorted(x for x in G if sum(x) == d)
    cam = Camino(g.m, g.big)
    objs = []
    for k in range(1, kmax + 1):
        a2 = g.a[:]
        a2[p] += k
        objs.append(num_objetivo(geom.Geo(g.m, g.big, a2)))
    for f in cam.firmas_monotonas(T):
        ok = True
        for k in range(1, kmax + 1):
            T2 = []
            for t, i in zip(T, f):
                q = list(t)
                q[i] += k
                T2.append(tuple(q))
            if num_union(T2) != objs[k - 1]:
                ok = False
                break
        if ok:
            return f
    return None


if __name__ == "__main__":
    modo = sys.argv[1]
    if modo == "cat":
        ms = [int(x) for x in sys.argv[2:]]
        for m in ms:
            cat = geom.catalogo(m)
            tot = recto = 0
            sin = []
            t0 = time.time()
            for gi, big in enumerate(cat):
                g = geom.Geo(m, big, [1] * m)
                G = ideal_dprima(m, big)
                assert G is not None
                assert hilb(G) == geom.hvec_recursivo(g)
                for p in range(m):
                    tot += 1
                    if apice_recto(g, G, p) is not None:
                        recto += 1
                    else:
                        sin.append((gi, p))
            print("m", m, "pares", tot, "con apice recto sobre D'", recto, "sin:", len(sin), sin[:8],
                  "seg", round(time.time() - t0, 1), flush=True)
