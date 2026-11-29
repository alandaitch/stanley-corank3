"""Tablero interior en perfiles numericos al azar: control de filas (apoyo y conteos).

Genera rayos al azar y exteriores inventadas con la suma de pares correcta.
Si valen las hipotesis numericas de una variante, arma las filas y las controla.
Tambien cuenta los casos donde D' no termina pese a las hipotesis (no deberia haber).
"""
import random
import sys

import base as B
import triangulo as T


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    con = {1: 0, 2: 0}
    ok = {1: 0, 2: 0}
    malos = 0
    hechos = 0
    while hechos < N:
        t = rng.randint(3, 9)
        rayos = sorted(rng.randint(1, rng.choice([2, 3, 5, 9, 14])) for _ in range(t))
        E = sum(rayos[i] * rayos[j] for i in range(t) for j in range(i + 1, t))
        lmax = rng.randint(3, t)
        if lmax * (lmax - 1) // 2 > E:
            continue
        ext, resto = [lmax], E - lmax * (lmax - 1) // 2
        dens = rng.choice([0.05, 0.2, 0.5])
        while resto > 0:
            l = rng.randint(3, lmax) if rng.random() < dens else 2
            if l * (l - 1) // 2 <= resto:
                ext.append(l)
                resto -= l * (l - 1) // 2
        hechos += 1
        orden = tuple(rayos)
        for var in (1, 2):
            d = T.datos(orden, ext, var)
            if d is None or not T.hipotesis(d[0], d[1], d[2]):
                continue
            con[var] += 1
            filas, hip = T.filas_tablero(orden, ext, var)
            if filas is None:
                malos += 1
                print("D' NO TERMINA CON HIPOTESIS", orden, sorted(set(ext)), var, hip, flush=True)
                continue
            good, msg = B.filas_ok(orden, filas, B.b_de(ext))
            if good:
                ok[var] += 1
            else:
                malos += 1
                print("FILAS MALAS", orden, var, msg, flush=True)
    print("perfiles", hechos, "con hipotesis por variante", con, "certificados correctos", ok, "fallas", malos)


if __name__ == "__main__":
    main()
