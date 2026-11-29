"""Teorema de las exteriores cortas: toda exterior tiene a lo sumo tres puntos.

Construccion: el rayo mayor va al final. Cada fila recibe dominos desde la izquierda.
Las demas celdas son unidades. Tramos de ancho <= 2 no prohiben ningun extremo.
"""
import sys

import base as B


def filas_tres(orden, c3):
    """Filas de E(orden) con exactamente c3 dominos. Devuelve None si no caben."""
    om = B.anchos(orden)
    falta = c3
    out = []
    for w in om:
        d = min(falta, w // 2)
        falta -= d
        ends = {2 * (i + 1) for i in range(d)} | set(range(2 * d + 1, w + 1))
        out.append(ends)
    return out if falta == 0 else None


def main():
    mmax = int(sys.argv[1])
    pf = B.catalogo_perfiles(mmax)
    tot = ok = mal = 0
    for (rayos, ext), (m, R, p) in sorted(pf.items()):
        if ext and ext[0] >= 4:
            continue
        if len(rayos) < 2:
            continue
        tot += 1
        orden = tuple(sorted(rayos))
        c3 = sum(1 for l in ext if l == 3)
        filas = filas_tres(orden, c3)
        if filas is None:
            print("NO CABE", rayos, ext)
            mal += 1
            continue
        b = B.b_de(list(ext))
        good, msg = B.filas_ok(orden, filas, b)
        if good:
            good, msg = B.verificar_ideal(m, R, p, orden, filas, pesos_a=(1, 2, 4))
        if good:
            ok += 1
        else:
            mal += 1
            print("MAL", rayos, ext, msg)
    print("perfiles con exteriores <= 3:", tot, "ideales correctos:", ok, "fallas:", mal)


if __name__ == "__main__":
    main()
