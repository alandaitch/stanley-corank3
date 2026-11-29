"""Familia general: TD(s, g) por p con una o dos exteriores aisladas. Perfil y, si se pide, geometria.

Rayos grandes j = 0..s-1, con puntos (j, x), x en Z_g, g primo, s <= g - 1.
Bloques B(a, b) = {(j, a j + b)}. Clases paralelas por B(a0, b0): S_lam = {(a, lam (a - a0) + b0)},
con lam fuera de {0, -1, ..., -(s-1)}. Hay g - s valores de lam.
M1 = B(0, 0) con c1 puntos chicos (pendientes lam del primer grupo).
M2 = B(1, b0) con c2 puntos chicos (otras pendientes). Hace falta c1 + c2 <= g - s.
El punto chico de pendiente lam esta en los g bloques de su clase.
Uso: python3 hueco_td.py gmax
"""
import itertools
import sys
from collections import Counter

import rayos as R
import mixto as M
import forzada as F
from cobertura import hipotesis


def construir(g, s, c1, c2):
    assert s <= g - 1 and c1 + c2 <= g - s
    lams = [x for x in range(g) if all((x + j) % g != 0 for j in range(s))]
    L1, L2 = lams[:c1], lams[c1:c1 + c2]
    def pt(j, x):
        return 1 + j * g + (x % g)
    xs = [s * g + 1 + i for i in range(c1)]
    ys = [s * g + 1 + c1 + i for i in range(c2)]
    m = s * g + c1 + c2 + 1
    a0, b0 = 1, 0
    # b0 tal que ningun punto de M1 quede dos veces: basta que B(1, b0) != B(0, 0)
    rectas = [tuple([0] + [pt(j, x) for x in range(g)]) for j in range(s)]
    rectas += [(0, x) for x in xs + ys]
    for a in range(g):
        for b in range(g):
            B = [pt(j, a * j + b) for j in range(s)]
            for i, lam in enumerate(L1):
                if b == (lam * a) % g:
                    B.append(xs[i])
            for i, lam in enumerate(L2):
                if b == (lam * (a - a0) + b0) % g:
                    B.append(ys[i])
            rectas.append(tuple(sorted(B)))
    return m, rectas


def es_lineal(m, rectas):
    cuenta = Counter()
    for L in rectas:
        for pq in itertools.combinations(sorted(L), 2):
            cuenta[pq] += 1
    return len(cuenta) == m * (m - 1) // 2 and set(cuenta.values()) == {1}


def criterios(rayos, exts):
    """Lista de los criterios probados que valen."""
    out = []
    if hipotesis(rayos[0], rayos[1:], exts)[0]:
        out.append("(B)")
    if R.presupuesto_ronda1(rayos[0], rayos[1:], exts):
        out.append("(B')")
    if M.probar_perfil(rayos, exts, True) == "ok":
        out.append("pegado")
    elif M.probar_perfil(rayos, exts, False) == "ok":
        out.append("exterior")
    if rayos[0] >= max(exts):
        qs = [q for q in range(1, max(exts) - 2) if F.hipotesis(rayos, exts, q)]
        if qs:
            out.append("forzada q=%s" % qs)
        else:
            qs = [q for q in range(1, max(exts) - 2) if F.hipotesis_ronda1(rayos, exts, q)]
            if qs:
                out.append("forzada con primera ronda q=%s" % qs)
    return out


if __name__ == "__main__":
    gmax = int(sys.argv[1])
    fuera = []
    cuenta = Counter()
    for g in (7, 11, 13, 17, 19, 23):
        if g > gmax:
            break
        for s in range(3, g - 2):
            for c2 in range(0, (g - s) // 2 + 1):
                for c1 in range(max(c2, 2), g - s - c2 + 1):
                    m, rectas = construir(g, s, c1, c2)
                    if g <= 11:
                        assert es_lineal(m, rectas), (g, s, c1, c2)
                    rayos = tuple(sorted((len(L) - 1 for L in rectas if 0 in L), reverse=True))
                    exts = tuple(sorted((len(L) for L in rectas if 0 not in L), reverse=True))
                    cr = criterios(rayos, exts)
                    T = R.tablero_rayos(rayos[0], rayos[1:], exts) is not None
                    assert T, ("el algoritmo T falla", g, s, c1, c2)
                    cuenta[len(cr) > 0] += 1
                    if not cr:
                        fuera.append((m, g, s, c1, c2))
        print("g <= %d | espacios %d | con algun criterio probado: %d | sin ninguno: %d" % (g, sum(cuenta.values()), cuenta[True], cuenta[False]), flush=True)
    for x in sorted(fuera)[:10]:
        print("   sin ningun criterio: %d puntos, g=%d s=%d c1=%d c2=%d (el algoritmo T termina)" % x)
