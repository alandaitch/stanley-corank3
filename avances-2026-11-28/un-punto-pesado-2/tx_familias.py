"""Teoremas T, TX y TX' (deslizantes) en la familia AG(2,q) mas c puntos del infinito (perfiles numericos).

Punto afin p: c rayos de q, q+1-c de q-1; exteriores c(q-1) de q+1, (q+1-c)(q-1) de q, y la recta
del infinito con c puntos. Punto del infinito p: q rayos de q y uno de c-1; exteriores (c-1)q de q+1
y (q+1-c)q de q. Uso: python3 tx_familias.py QMAX
"""
import sys

import torres_ext as X
import torres_flex as T


def completar(rayos, ext):
    pares = sum(rayos[i] * rayos[j] for i in range(len(rayos)) for j in range(i + 1, len(rayos)))
    usados = sum(l * (l - 1) // 2 for l in ext)
    assert usados <= pares, (rayos, ext)
    return ext + [2] * (pares - usados)


def perfiles(q, c):
    out = []
    rayos = (q,) * c + (q - 1,) * (q + 1 - c)
    ext = [q + 1] * (c * (q - 1)) + [q] * ((q + 1 - c) * (q - 1)) + ([c] if c >= 2 else [])
    out.append(("afin", rayos, ext))
    if c >= 1:
        rayos = (q,) * q + ((c - 1,) if c >= 2 else ())
        ext = [q + 1] * ((c - 1) * q) + [q] * ((q + 1 - c) * q)
        out.append(("infinito", rayos, ext))
    return out


def main():
    qmax = int(sys.argv[1])
    for q in range(3, qmax + 1):
        lin = []
        for c in range(0, q + 2):
            for tipo, rayos, ext in perfiles(q, c):
                ext = completar(rayos, ext)
                ords = [tuple(sorted(rayos)), tuple(sorted(rayos, reverse=True))]
                st = "T" if T.buscar(rayos, ext, ords) else ("TX" if X.buscar(rayos, ext, ords) else ("TX'" if X.buscar_mixto(rayos, ext, ords) else "-"))
                lin.append("c=%d %s:%s" % (c, tipo[0], st))
        print("q=%d" % q, " ".join(lin), flush=True)


if __name__ == "__main__":
    main()
