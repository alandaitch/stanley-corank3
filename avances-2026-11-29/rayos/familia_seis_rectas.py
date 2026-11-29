"""Familia de seis rectas en PG(2, q).

N es la union de tres rectas por p y de un triangulo con un vertice en cada una.
La configuracion es unica salvo proyectividad: p y los tres vertices forman un marco.
Para cada q muestra el perfil, los criterios de esta carpeta, los datos de (B') y el algoritmo T.
Uso: python3 familia_seis_rectas.py q1 q2 ...
"""
import os
import sys
from collections import Counter
from math import comb

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import rayos as R
import grandes as G
import hueco_td as HT


def seis_rectas(q):
    m, rectas = G.plano_proyectivo(q)
    p = 0
    por_p = [L for L in rectas if p in L][:3]
    v = [next(x for x in L if x != p) for L in por_p]

    def recta(a, b):
        return next(L for L in rectas if a in L and b in L)

    lados = [recta(v[0], v[1]), recta(v[1], v[2]), recta(v[0], v[2])]
    assert all(p not in L for L in lados) and len(set(map(tuple, lados))) == 3
    puntos = sorted(set(x for L in por_p + lados for x in L))
    m2, r2 = G.restringir(rectas, puntos)
    return m2, r2, puntos.index(p)


if __name__ == "__main__":
    for q in [int(x) for x in sys.argv[1:]]:
        m, rectas, p = seis_rectas(q)
        assert m == 6 * q - 5
        rayos = tuple(sorted((len(L) - 1 for L in rectas if p in L), reverse=True))
        exts = tuple(sorted((len(L) for L in rectas if p not in L), reverse=True))
        k = sum(rayos[1:]); J = max(exts) - 2; g2 = rayos[1]; e = len(exts)
        q1, W1, ok = R.primera_ronda(rayos[0], rayos[1:], exts)
        pide = k // 2 + comb(q1, 2) + q1 * (g2 + J - q1) + W1
        est = {}
        res = R.tablero_rayos(rayos[0], rayos[1:], exts, "comprimido", est)
        desp = est["desp_u0"] + est["desp_reg"] + est["desp_sal"] if res is not None else -1
        print("q = %d | %d puntos | rayos %s | exteriores %s | e = %d | q1 = %d, W1 = %d, (B') pide %d | criterios: %s | T termina: %s, desperdicio %d" % (
            q, m, dict(Counter(rayos)), dict(sorted(Counter(exts).items(), reverse=True)), e, q1, W1, pide,
            ",".join(HT.criterios(rayos, exts)) or "ninguno", res is not None, desp), flush=True)
