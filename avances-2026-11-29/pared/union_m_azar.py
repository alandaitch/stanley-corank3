"""Teorema M con ordenes al azar en todos los pares de un archivo de caza_union.py.

Uso: python3 union_m_azar.py SEGUNDOS_POR_CASO SEMILLA ARCHIVO_JSON MODULO RESTO
Usa `union_m_ordenes.buscar`: A con hasta dos rayos, B en orden al azar, criterio HT entero.
Procesa los casos con indice congruente a RESTO modulo MODULO, ordenados por cantidad de puntos.
"""
import json
import sys
import time
from collections import Counter
from random import Random

import base as B
import union_m_ordenes as O


def main():
    tope, semilla, arch, mod, resto = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    rng = Random(semilla)
    casos = sorted(json.load(open(arch)), key=lambda d: d["m"])
    total = cubiertos = 0
    t0 = time.time()
    for i, d in enumerate(casos):
        if i % mod != resto:
            continue
        m, R, p = d["m"], [tuple(L) for L in d["R"]], d["p"]
        rayos, ext = B.perfil_completo(m, R, p)
        res, vistos = O.buscar(m, R, p, tope, rng)
        total += 1
        cubiertos += res is not None
        print("%d puntos en PG(2,%d) | rayos %s | exteriores %s | M con orden al azar: %s | ordenes vistos %d" % (
            m, d["q"], dict(sorted(Counter(rayos).items(), reverse=True)), dict(sorted(Counter(ext).items(), reverse=True)),
            "NO" if res is None else "A %s por %s, B %s, filas %s" % res, vistos), flush=True)
    print("casos %d | con algun orden %d | sin ninguno %d | seg %.0f" % (total, cubiertos, total - cubiertos, time.time() - t0))


if __name__ == "__main__":
    main()
