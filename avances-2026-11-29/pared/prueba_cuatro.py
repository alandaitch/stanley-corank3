"""Teorema Q fuera del catalogo: perfiles numericos y espacios con nombre.

1. Cuatro rayos al azar con al menos uno de tres puntos o mas. Exteriores inventadas de 2, 3 y 4 puntos
   con c4 <= g1 g2 y la suma de pares correcta. Controla filas (apoyo y conteos).
2. Espacios de grandes.py con exteriores de a lo sumo cuatro puntos. Verifica el ideal contra h.
"""
import random
import sys

import base as B
import cuatro as Q
sys.path.insert(0, B.UPP2)
import grandes as G  # noqa: E402


def main():
    rng = random.Random(11)
    hechos = buenos = 0
    while hechos < 4000:
        g = sorted(rng.randint(1, 12) for _ in range(4))
        if g[-1] < 3:
            continue
        E = sum(g[i] * g[j] for i in range(4) for j in range(i + 1, 4))
        c4 = rng.randint(0, min(g[0] * g[1], E // 6))
        resto = E - 6 * c4
        c3 = rng.randint(0, resto // 3)
        c2 = resto - 3 * c3
        ext = [4] * c4 + [3] * c3 + [2] * c2
        hechos += 1
        filas = Q.filas_cuatro(tuple(g), c3, c4)
        if filas is None:
            print("FALLA", g, c4, c3, c2)
            continue
        ok, msg = B.filas_ok(tuple(g), filas, B.b_de(ext))
        buenos += ok
        if not ok:
            print("MAL", g, c4, c3, c2, msg)
    print("perfiles numericos de cuatro rayos:", hechos, "certificados correctos:", buenos)
    tot = aplica = ok = 0
    vistos = set()
    for nom, m, R in G.familia():
        if m > 40:
            continue
        for p in range(m):
            rayos, ext = B.perfil_completo(m, R, p)
            if ext[0] != 4 or (rayos, ext) in vistos or len(rayos) < 2:
                continue
            vistos.add((rayos, ext))
            tot += 1
            orden = tuple(sorted(rayos))
            filas = Q.filas_cuatro(orden, sum(1 for l in ext if l == 3), sum(1 for l in ext if l == 4))
            if filas is None:
                continue
            aplica += 1
            good, msg = B.filas_ok(orden, filas, B.b_de(list(ext)))
            if good:
                good, msg = B.verificar_ideal(m, R, p, orden, filas, pesos_a=(1, 3))
            ok += good
            if not good:
                print("MAL", nom, p, rayos, msg)
    print("espacios grandes con mayor exterior 4: perfiles", tot, "con hipotesis", aplica, "ideales correctos", ok)


if __name__ == "__main__":
    main()
