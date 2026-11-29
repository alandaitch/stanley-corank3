"""Cobertura del teorema de las cintas en el catalogo.

Uso: python3 exp_cintas_cat.py MMAX
Mira los perfiles con alguna exterior de cuatro o mas puntos. Verifica cada ideal contra h.
"""
import sys
import time

import base as B
import cintas as C


def main():
    mmax = int(sys.argv[1])
    pf = B.catalogo_perfiles(mmax)
    duros = {k: v for k, v in pf.items() if k[1] and k[1][0] >= 4 and len(k[0]) >= 2}
    t0 = time.time()
    ok = mal = sin = 0
    limite = 0
    for (rayos, ext), (m, R, p) in sorted(duros.items()):
        r = C.buscar(rayos, ext, tiempo=10)
        if r is None:
            sin += 1
            if max(rayos) < ext[0] - 1:
                limite += 1
            continue
        o, filas, n, x = r
        good, msg = B.verificar_ideal(m, R, p, o, filas, pesos_a=(1, 3))
        if good:
            ok += 1
        else:
            mal += 1
            print("MAL", rayos, ext, o, n, x, msg, flush=True)
    print("perfiles duros", len(duros), "con cintas", ok, "verificacion mala", mal,
          "sin cintas", sin, "de ellos con exterior mas larga que todo rayo mas uno:", limite,
          "seg", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
