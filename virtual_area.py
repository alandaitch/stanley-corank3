"""Conjunto de vectores de area alcanzables por pilas virtuales alternadas.

Parametros: K (fila final de K unos) y k filas (totales K + k - 1, ..., K).
Vector: GG_c = suma en las filas del exceso sobre el nivel c, c = 1..C.
Calcula el conjunto por programacion dinamica en tiempo inverso y estudia su envolvente convexa.
"""
import itertools
import sys
import numpy as np


def convex(full):
    N = [full[c - 1] - full[c] for c in range(1, len(full))]
    return all(N[i] >= N[i + 1] for i in range(len(N) - 1)) and N[-1] >= 0


def reachable(K, k, C):
    """Devuelve el conjunto de vectores (GG_1..GG_C). Niveles 1..C; exceso nulo en el nivel C+1."""
    L = C
    start = (tuple([0] * L), tuple([0] * L))   # (g actual, area acumulada)
    cur = {start}
    W = K
    for step in range(k - 1):
        W += 1
        nxt = set()
        for g, area in cur:
            for x in itertools.product((0, 1), repeat=L):
                g2 = tuple(g[c] + x[c] for c in range(L))
                if not convex((W,) + g2 + (0,)):
                    continue
                nxt.add((g2, tuple(area[c] + g2[c] for c in range(L))))
        cur = nxt
    return {a for _, a in cur}


if __name__ == "__main__":
    K, k, C = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    S = reachable(K, k, C)
    pts = np.array(sorted(S))
    print("K=%d k=%d C=%d | vectores alcanzables: %d" % (K, k, C, len(S)))
    print("  rangos por nivel:", [(int(pts[:, c].min()), int(pts[:, c].max())) for c in range(C)])
    if C >= 2 and len(S) > C + 1:
        from scipy.spatial import ConvexHull
        try:
            hull = ConvexHull(pts)
            eqs = set()
            for e in hull.equations:
                # normalizar a enteros chicos
                v = e[:-1]; off = e[-1]
                sc = min(abs(t) for t in v if abs(t) > 1e-9)
                eqs.add(tuple(round(t / sc, 6) for t in list(v) + [off]))
            print("  caras:", len(eqs))
            for e in sorted(eqs):
                print("    ", " + ".join("%g*G%d" % (e[c], c + 1) for c in range(C) if abs(e[c]) > 1e-9), "<=", -e[-1])
            # huecos: puntos enteros de la envolvente que no son alcanzables
            lo = pts.min(axis=0); hi = pts.max(axis=0)
            holes = []
            for p in itertools.product(*[range(int(lo[c]), int(hi[c]) + 1) for c in range(C)]):
                if p in S:
                    continue
                if all(np.dot(e[:-1], p) + e[-1] <= 1e-7 for e in hull.equations):
                    holes.append(p)
            print("  huecos enteros dentro de la envolvente:", len(holes), holes[:10])
        except Exception as ex:
            print("  envolvente no calculada:", ex)
