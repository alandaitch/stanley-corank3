"""Sistema entero del teorema T en familias numericas (sin construir la geometria).

AG(q) en un punto afin: t = q+1 rayos de q-1; q^2-1 exteriores de q puntos.
PG(q) menos un punto, en un punto: q rayos de q y uno de q-1; exteriores: q^2-q de q+1 y q de q.
Uso: python3 torres_familias.py QMAX
"""
import sys

import torres_flex as T


def familia_ag(q):
    rayos = (q - 1,) * (q + 1)
    ext = [q] * (q * q - 1)
    return rayos, ext


def familia_pgp(q):
    rayos = (q,) * q + (q - 1,)
    ext = [q + 1] * (q * q - q) + [q] * q
    return rayos, ext


def main():
    qmax = int(sys.argv[1])
    for q in range(3, qmax + 1):
        out = []
        for nom, f in (("AG", familia_ag), ("PG-p", familia_pgp)):
            rayos, ext = f(q)
            pares = sum(rayos[i] * rayos[j] for i in range(len(rayos)) for j in range(i + 1, len(rayos)))
            usados = sum(l * (l - 1) // 2 for l in ext)
            ext = ext + [2] * (pares - usados)
            ords = [tuple(sorted(rayos)), tuple(sorted(rayos, reverse=True))]
            s = T.buscar(rayos, ext, ords)
            out.append("%s %s" % (nom, "T" if s else "-"))
        print("q=%d" % q, " | ".join(out), flush=True)


if __name__ == "__main__":
    main()
