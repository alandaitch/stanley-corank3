"""Experimento 26: el ideal de las etiquetas de los vertices de un arreglo tropical genuino.

Para cada cruce c se arma el monomio de exponentes tau_k(c):
  tau_k(c) = peso de las rectas tropicales con c en su sector abierto k.
I es el ideal generado por esos monomios.
Se revisa: (1) todo monomio de grado n - 2 esta en I;
           (2) los monomios de grado <= n - 3 fuera de I son la clausura de las caras t_F(a).
"""
import itertools
import random
import sys
from exp25 import corte, arreglo_azar, analizar
from pelar import clausura


def sector_abierto(c, v):
    """Sector abierto de la recta de apice v que contiene a c, o None si c esta sobre la recta."""
    vals = (0, c[0] - v[0], c[1] - v[1])
    mx = max(vals)
    ks = [k for k in range(3) if vals[k] == mx]
    return ks[0] if len(ks) == 1 else None


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    reps = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    bien = mal = 0
    for _ in range(reps):
        m = rng.randint(4, 6)
        ap = arreglo_azar(m, rng.randint(m, m + 2), rng)
        r = analizar(ap)
        if r is None:
            continue
        big, tipos = r
        a = [rng.randint(1, 3) for _ in range(m)]
        n = sum(a)
        d = n - 3
        cruces = set(corte(ap[i], ap[j]) for i, j in itertools.combinations(range(m), 2))
        gens = []
        for c in cruces:
            e = [0, 0, 0]
            for p in range(m):
                k = sector_abierto(c, ap[p])
                if k is not None:
                    e[k] += a[p]
            gens.append((e[1], e[2], e[0]))  # mismo orden de coordenadas que exp25
        def enI(mon):
            return any(all(mon[i] >= g[i] for i in range(3)) for g in gens)
        fuera = set()
        ok = True
        for x in range(n - 1):
            for y in range(n - 1 - x):
                for z in range(n - 1 - x - y):
                    mon = (x, y, z)
                    if not enI(mon):
                        if x + y + z == n - 2:
                            ok = False
                        fuera.add(mon)
        T = [tuple(sum(a[p] for p in range(m) if col[p] == k) - 1 for k in (1, 2, 0)) for col in tipos]
        if ok and fuera == clausura(T):
            bien += 1
        else:
            mal += 1
            if mal <= 3:
                print("DIFERENCIA", ap, a)
    print("arreglos", bien + mal, "coinciden", bien, "difieren", mal)
