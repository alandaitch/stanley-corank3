"""Controla con mi verificador las cuadrículas del paso que arma el autor.

Para cada vector de mi región con 2m + 4 <= n <= nmax, pide la cuadrícula a
induccion.construir (caja negra). Mi verificador controla reglas, alturas y conteo.
Repite el modo `induccion` del autor con un verificador independiente.

Uso: python3 paso_autor.py m nmax
"""
import functools
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos'))
import nucleo as nu  # noqa: E402
import induccion as ind  # noqa: E402

h3 = functools.lru_cache(None)(nu.h3max_dp)


def main(m, nmax):
    total = 0
    for n in range(2 * m + 4, nmax + 1):
        t0 = time.time()
        R = nu.region(n, m, h3)
        for v in R:
            nu.verifica(n, m, nu.de_enteros(ind.construir(v)), v)
        total += len(R)
        print(f'm={m} n={n}: {len(R)} cuadrículas del autor aprobadas por mi verificador '
              f'({time.time() - t0:.1f} s)', flush=True)
    print(f'm={m}: {total} cuadrículas del paso, todas aprobadas', flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
