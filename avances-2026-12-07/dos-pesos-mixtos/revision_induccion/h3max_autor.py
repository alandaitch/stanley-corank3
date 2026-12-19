"""Compara induccion.h3max (el del autor) con mi fuerza bruta sobre multiconjuntos.

Recorre 2 <= m <= mmax, 4 <= n <= nmax y todo (C, V) con C, V <= binom(m, 2).
Si la fuerza bruta no halla enteros admisibles, h3max debe dar None.

Uso: python3 h3max_autor.py mmax nmax
"""
import os
import sys
from math import comb

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos'))
import nucleo as nu  # noqa: E402
import induccion as ind  # noqa: E402


def main(mmax, nmax):
    total = 0
    for m in range(2, mmax + 1):
        K = comb(m, 2)
        cuenta = 0
        for n in range(4, nmax + 1):
            tabla = nu.h3max_bruto(n, m)
            for C in range(K + 1):
                for V in range(K + 1):
                    assert ind.h3max(n, m, C, V) == tabla.get((C, V)), (n, m, C, V)
                    cuenta += 1
        total += cuenta
        print(f'm={m}, 4 <= n <= {nmax}: {cuenta} triples (n, C, V), induccion.h3max igual '
              f'a la fuerza bruta', flush=True)
    print(f'total: {total} triples, sin diferencias', flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
