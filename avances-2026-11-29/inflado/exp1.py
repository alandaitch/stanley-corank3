"""Experimento 1: familias de particiones sobre la pila D' para todo par (S, p) del catalogo.

Familias: ejes (x, y, z); caminos en un plano (particion independiente de una coordenada);
apices rectos. Para cada exito se verifica T^(a-1) contra el conteo de bases, a = 1..5.
Uso: python3 exp1.py m [m ...]
"""
import sys
import time
from collections import Counter
from base import (filas_dprima, ideal_pila, hilb, rango2, Part, apice, camino, eje, prueba,
                  verificar, rayos)
import geom


def caminos(G, libre):
    """Prefijos de caminos en el plano de las otras dos coordenadas hasta salir de la proyeccion."""
    otras = [i for i in range(3) if i != libre]
    proj = set((m[otras[0]], m[otras[1]]) for m in G)
    out = []

    def rec(q, word):
        if q not in proj:
            out.append(list(word))
            return
        for t, c in enumerate(otras):
            q2 = list(q)
            q2[t] += 1
            word.append(c)
            rec(tuple(q2), word)
            word.pop()
    rec((0, 0), [])
    return out


def familias(G, T, hc, d):
    res = {}
    for i, nom in ((2, "eje_z"), (0, "eje_x"), (1, "eje_y")):
        P = eje(i)
        if prueba(P, G, T, hc):
            res[nom] = P
    for libre, nom in ((2, "camino_xy"), (0, "camino_yz"), (1, "camino_xz")):
        for w in caminos(G, libre):
            P = camino(w, libre)
            if prueba(P, G, T, hc):
                res[nom] = P
                res[nom + "_w"] = w
                break
    R = d + 3
    vals = [x + 0.5 for x in range(-R, R)]
    hecho = False
    for al in vals:
        for be in vals:
            P = apice(al, be)
            if prueba(P, G, T, hc):
                res["apice"] = P
                res["apice_c"] = (al, be)
                hecho = True
                break
        if hecho:
            break
    return res


if __name__ == "__main__":
    for m in [int(x) for x in sys.argv[1:]]:
        cat = geom.catalogo(m)
        t0 = time.time()
        cuenta = Counter()
        sin = []
        malos = []
        tot = 0
        for gi, big in enumerate(cat):
            rows = filas_dprima(m, big)
            assert rows is not None
            G = ideal_pila(rows)
            d = m - 3
            assert hilb(G) == geom.hvec_subsets(geom.Geo(m, big, [1] * m)), (gi, rows)
            T = [x for x in G if sum(x) == d]
            K = max([len(L) for L in big], default=2)
            for p in range(m):
                tot += 1
                ry = rayos(m, big, p)
                hc = rango2(ry)
                enmax = (K - 1) in ry
                res = familias(G, T, hc, d)
                fams = sorted(k for k in res if not k.endswith("_w") and not k.endswith("_c"))
                for f in fams:
                    cuenta[(f, enmax)] += 1
                    if not verificar(res[f], T, m, big, p):
                        malos.append((gi, p, f))
                cuenta[("alguna", enmax)] += bool(fams)
                cuenta[("camino_xz o camino_yz", enmax)] += ("camino_xz" in fams or "camino_yz" in fams)
                cuenta[("algun camino", enmax)] += any(f.startswith("camino") for f in fams)
                cuenta[("total", enmax)] += 1
                if not fams:
                    sin.append((gi, p, ry, rows))
        print("m", m, "pares", tot, "seg", round(time.time() - t0, 1))
        for k in sorted(cuenta):
            print("  ", k, cuenta[k])
        print("  fallas de verificacion:", malos[:5], len(malos))
        print("  sin familia:", len(sin))
        for s in sin[:6]:
            print("    ", s)
        sys.stdout.flush()
