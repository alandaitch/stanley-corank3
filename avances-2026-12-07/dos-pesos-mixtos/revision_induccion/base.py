"""Control propio de la base del Teorema 4 (INDUCCION, §4).

Para cada m pedido y cada n de 4 a 2m + 3:
  1. compara mi región con induccion.region (mismo conjunto);
  2. compara h3max por programación dinámica y por fuerza bruta (m <= 6);
  3. corre mi búsqueda exacta (de derecha a izquierda) y controla R_m(n) ⊆ vectores con cuadrícula;
  4. compara mi conjunto de vectores con cuadrícula con induccion.con_cuadricula;
  5. controla con mi verificador el testigo de induccion.base para cada vector de la región;
  6. reconstruye mis propios testigos para una muestra y los controla.

Uso: python3 base.py m [m ...]
"""
import functools
import os
import random
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos'))
import nucleo as nu  # noqa: E402
import induccion as ind  # noqa: E402

h3 = functools.lru_cache(None)(nu.h3max_dp)


def una_m(m, muestra=300, semilla=7):
    rng = random.Random(semilla + m)
    total = 0
    for n in range(4, 2 * m + 4):
        t0 = time.time()
        mia = nu.region(n, m, h3)
        suya = ind.region(n, m)
        assert set(mia) == set(suya) and len(mia) == len(suya), ('región distinta', n, m)
        if m <= 6:
            tabla = nu.h3max_bruto(n, m)
            K = m * (m - 1) // 2
            for C in range(0, K + 1):
                for V in range(0, K + 1):
                    assert tabla.get((C, V)) == h3(n, m, C, V), ('h3max', n, m, C, V)
        vec, guardado = nu.busqueda(n, m, guardar=True)
        faltan = [v for v in mia if v not in vec]
        assert not faltan, ('sin cuadrícula en mi búsqueda', faltan[:5])
        suyos = ind.con_cuadricula(n, m)
        assert vec == suyos, ('búsquedas distintas', n, m, len(vec), len(suyos),
                              sorted(vec - suyos)[:3], sorted(suyos - vec)[:3])
        for v in mia:
            f = ind.base(v)
            assert f is not None
            nu.verifica(n, m, nu.de_enteros(f), v)
        ind._capas.pop((n, m), None)
        elegidos = mia if len(mia) <= muestra else rng.sample(mia, muestra)
        for v in elegidos:
            f = nu.testigo(n, m, v, guardado)
            nu.verifica(n, m, f, v)
        fuera = sorted(vec - set(mia))
        total += len(mia)
        print(f'm={m} n={n}: región {len(mia)} (igual a induccion.region); '
              f'mi búsqueda: {len(vec)} vectores con cuadrícula, contiene la región, '
              f'igual a con_cuadricula; {len(mia)} testigos de induccion.base controlados; '
              f'{len(elegidos)} testigos propios controlados; '
              f'{len(fuera)} vectores con cuadrícula fuera de la región ({time.time() - t0:.1f} s)',
              flush=True)
    print(f'm={m}: {total} vectores de la región, todos con cuadrícula controlada', flush=True)


if __name__ == '__main__':
    for m in map(int, sys.argv[1:]):
        una_m(m)
