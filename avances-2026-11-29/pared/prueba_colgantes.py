"""Pruebas de las torres colgantes y del teorema de los rayos largos.

1. TD(4,q) y TD(5,q) con q primo grande: el centro tiene rayos largos. Verifica el ideal contra h.
2. Perfiles numericos al azar con rayos largos: controla las filas (apoyo y conteos).
"""
import itertools
import random
import sys
import time

import base as B
import colgantes as H
sys.path.insert(0, B.UPP2)
import torres  # noqa: E402


def espacio_td(t, q):
    n, rr, c = torres.td_afin(t, q)
    R = [tuple(sorted(r)) for r in rr]
    cub = set()
    for r in R:
        cub.update(itertools.combinations(r, 2))
    R += [pq for pq in itertools.combinations(range(n), 2) if pq not in cub]
    return n, R, c


def main():
    for t, q in ((3, 7), (4, 19), (4, 23), (5, 41)):
        m, R, p = espacio_td(t, q)
        rayos, ext = B.perfil_completo(m, R, p)
        cota, bajo = H.cota_rayos_largos(rayos, ext)
        orden = tuple(sorted(rayos))
        t0 = time.time()
        r = H.colgantes(orden, ext, modo="redondeo")
        if r is None:
            print("TD(%d,%d) cota %.1f rayos %s: el redondeo no cabe" % (t, q, cota, set(rayos)))
            continue
        filas, tor = r
        ok, msg = B.filas_ok(orden, filas, B.b_de(list(ext)))
        okI, msgI = (None, "sin verificar")
        if m <= 100:
            okI, msgI = B.verificar_ideal(m, R, p, orden, filas, pesos_a=(1, 3))
        print("TD(%d,%d) puntos %d cota %.1f rayos bajo la cota %d filas %s ideal %s seg %.1f"
              % (t, q, m, cota, bajo, msg, msgI, time.time() - t0), flush=True)
    # perfiles numericos: rayos largos, exteriores inventadas con la suma de pares correcta
    rng = random.Random(5)
    hechos = buenos = 0
    while hechos < 300:
        t = rng.randint(3, 7)
        lmax = rng.randint(3, t)
        base = lmax * (lmax - 1) ** 2 // 2
        rayos = sorted(rng.randint(base, base + 12) for _ in range(t - 1)) + [0]
        rayos[-1] = rng.randint(1, base + 12)
        E = sum(rayos[i] * rayos[j] for i in range(t) for j in range(i + 1, t))
        ext, resto = [lmax], E - lmax * (lmax - 1) // 2
        while resto > 0:
            l = rng.randint(2, lmax)
            if l * (l - 1) // 2 <= resto:
                ext.append(l)
                resto -= l * (l - 1) // 2
        orden = tuple([rayos[-1]] + sorted(rayos[:-1]))
        r = H.colgantes(orden, ext, modo="redondeo")
        hechos += 1
        if r is None:
            print("FALLA numerica", orden, sorted(set(ext)))
            continue
        ok, msg = B.filas_ok(orden, r[0], B.b_de(ext))
        buenos += ok
        if not ok:
            print("MAL", orden, msg)
    print("perfiles numericos con rayos largos:", hechos, "certificados correctos:", buenos)


if __name__ == "__main__":
    main()
