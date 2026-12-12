"""Cono de INDUCCION, §5: qué condición falla en los vectores reducidos fuera de la región.

Uso: python3 cono_causas.py m [m ...]
"""
import functools
import sys
from collections import Counter

import nucleo as nu
from lema3 import margenes, reducir

h3 = functools.lru_cache(None)(nu.h3max_dp)


def main(ms):
    for m in ms:
        for n in range(7, 2 * m + 4):
            causas, fuera = Counter(), 0
            for v in nu.region(n, m, h3):
                paso, w = reducir(v)
                mg = margenes(w)
                if mg is not None and min(mg.values()) >= 0:
                    continue
                fuera += 1
                if mg is None:
                    causas['(a) o h3max indefinido'] += 1
                else:
                    for k, x in mg.items():
                        if x < 0:
                            causas[f'({k})'] += 1
            print(f'cono m={m} n={n}: {fuera} reducidos fuera; fallas por condición '
                  f'{dict(sorted(causas.items()))}', flush=True)


if __name__ == '__main__':
    main(list(map(int, sys.argv[1:])))
