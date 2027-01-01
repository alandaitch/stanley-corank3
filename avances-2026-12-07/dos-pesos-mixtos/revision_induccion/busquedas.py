"""Compara mi búsqueda con induccion.con_cuadricula fuera de la base.

Las dos son programaciones dinámicas exactas, escritas por separado. Deben dar el
mismo conjunto de vectores con cuadrícula relajada para cada (n, m).

Uso: python3 busquedas.py n,m [n,m ...]
"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos'))
import nucleo as nu  # noqa: E402
import induccion as ind  # noqa: E402


def main(pares):
    for n, m in pares:
        t0 = time.time()
        mios, _ = nu.busqueda(n, m)
        suyos = ind.con_cuadricula(n, m)
        assert mios == suyos, ('distintas', n, m, sorted(mios - suyos)[:3], sorted(suyos - mios)[:3])
        print(f'n={n} m={m}: {len(mios)} vectores con cuadrícula en las dos búsquedas '
              f'({time.time() - t0:.1f} s)', flush=True)


if __name__ == '__main__':
    main([tuple(int(x) for x in a.split(',')) for a in sys.argv[1:]])
