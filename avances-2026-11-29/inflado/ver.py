"""Muestra filas de D', rayos y la muesca que usa cada camino_xy valido. Uso: python3 ver.py m [max]"""
import sys
from base import filas_dprima, ideal_pila, rango2, camino, prueba, rayos
import geom
from base import caminos


def muescas(rows, w):
    """Para cada piso, el ladrillo j cuya muesca visita el camino (o None)."""
    pts = [(0, 0)]
    for c in w:
        q = list(pts[-1])
        q[c] += 1
        pts.append(tuple(q))
    out = []
    for row in rows:
        W = sum(row)
        L = [0]
        for c in row:
            L.append(L[-1] + c)
        nots = {(L[j - 1], W - L[j]): j for j in range(1, len(row) + 1)}
        hit = None
        for q in pts:
            if q in nots:
                hit = (nots[q], row[nots[q] - 1])
                break
        out.append(hit)
    return out


if __name__ == "__main__":
    m = int(sys.argv[1])
    mx = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    cat = geom.catalogo(m)
    shown = 0
    for gi, big in enumerate(cat):
        rows = filas_dprima(m, big)
        G = ideal_pila(rows)
        T = [x for x in G if sum(x) == m - 3]
        K = max([len(L) for L in big], default=2)
        for p in range(m):
            ry = rayos(m, big, p)
            if (K - 1) not in ry:
                continue
            hc = rango2(ry)
            buenos = [w for w in caminos(G, 2) if prueba(camino(w, 2), G, T, hc)]
            print(gi, "p", p, "rectas", [len(L) for L in big], "rayos", ry, "filas", rows)
            for w in buenos[:3]:
                print("     camino", "".join("xy"[c] for c in w), "muescas (j, ladrillo)", muescas(rows, w))
            shown += 1
            if shown >= mx:
                sys.exit()
