"""La inducción del Teorema 4, entera con mi código: base con mi búsqueda, paso con mi
reducción (Lema 3) y mi anteposición (Lema 2). Cada cuadrícula final pasa mi verificador.
No usa segmentos/.

Uso: python3 induccion_propia.py m nmax [muestra]
  Recorre R_m(n) para 2m + 4 <= n <= nmax. Con muestra, toma ese número de vectores
  al azar por cada n.
"""
import functools
import random
import sys
import time

import nucleo as nu

h3 = functools.lru_cache(None)(nu.h3max_dp)
BLOQUES = {'terna': [nu.DW, nu.W_, nu.CERO], 'par': [nu.W_, nu.CERO], 'cero': [nu.CERO]}
_busquedas = {}
_testigos = {}


def base(v):
    if v not in _testigos:
        n, m = v[0], v[1]
        if (n, m) not in _busquedas:
            _busquedas[(n, m)] = nu.busqueda(n, m, guardar=True)[1]
        f = nu.testigo(n, m, v, _busquedas[(n, m)])
        assert f is not None, ('sin base', v)
        _testigos[v] = f
    return _testigos[v]


def reducir(v):
    n, m, H3, C, H, V = v
    if H3 >= m + 1:
        return 'terna', (n - 3, m, H3 - m, C, H, V)
    if H >= m:
        return 'par', (n - 2, m, H3, C, H - m, V)
    return 'cero', (n - 1, m, H3, C, H, V)


def construir(v):
    n, m = v[0], v[1]
    if n <= 2 * m + 3:
        return base(v)
    paso, w = reducir(v)
    assert nu.en_region(w, h3), ('reducido fuera', v, w)
    return [list(BLOQUES[paso]) + f for f in construir(w)]


def main(m, nmax, muestra=None, semilla=5):
    rng = random.Random(semilla)
    total = 0
    for n in range(2 * m + 4, nmax + 1):
        t0 = time.time()
        R = nu.region(n, m, h3)
        if muestra is not None and len(R) > muestra:
            R = rng.sample(R, muestra)
        for v in R:
            nu.verifica(n, m, construir(v), v)
        total += len(R)
        print(f'm={m} n={n}: {len(R)} cuadrículas propias controladas ({time.time() - t0:.1f} s)',
              flush=True)
    print(f'm={m}: {total} cuadrículas, todas relajadas y con el conteo del vector', flush=True)


if __name__ == '__main__':
    args = list(map(int, sys.argv[1:]))
    main(*args)
