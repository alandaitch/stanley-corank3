"""Paso inductivo del Teorema 4 sobre la base por bloques, con mi código.

Lee el archivo gzip de testigos de segmentos/bloques.py (fuera del repo). Para cada n
con 2m + 4 <= n <= nmax:
  1. Recorre R_m(n) con mi enumeración. Aplica mi Lema 3 hasta llegar a n <= 2m + 3.
     Controla que cada reducido esté en mi región, que no sea un excluido y que su
     vector final tenga testigo.
  2. En una muestra al azar arma la cuadrícula: el testigo de la base y, a su izquierda,
     los bloques del Lema 2. Controla cada cuadrícula con nucleo.verifica y su conteo.
     También controla el testigo de la base.
No usa código de segmentos/. Lee el archivo dos veces: la primera guarda solo claves.

Uso: python3 induccion_testigos.py m testigos.gz nmax muestra [n,m,H3,C,H,V ...]
  muestra = 0 arma todas las cuadrículas. Los vectores dados quedan excluidos de la base.
"""
import functools
import gzip
import random
import sys
import time
from collections import Counter
from math import comb

import nucleo as nu

h3 = functools.lru_cache(None)(nu.h3max_dp)
BLOQUES = {'terna': [nu.DW, nu.W_, nu.CERO], 'par': [nu.W_, nu.CERO], 'cero': [nu.CERO]}


def reducir(v):
    """Regla del Lema 3."""
    n, m, H3, C, H, V = v
    if H3 >= m + 1:
        return 'terna', (n - 3, m, H3 - m, C, H, V)
    if H >= m:
        return 'par', (n - 2, m, H3, C, H - m, V)
    return 'cero', (n - 1, m, H3, C, H, V)


def vectores(n, m):
    """R_m(n) por un recorrido con cotas, como lema3.py. Cada vector pasa en_region."""
    K = comb(m, 2)
    for C in range(1, K + 1):
        for V in range(0, K - C + 1):
            if 2 * C + V > n * (m // 2):
                continue
            hm = h3(n, m, C, V)
            if hm is None:
                continue
            for H3 in range(1, hm + 1):
                Hmax = min(comb(n, 2) - C - 3 * H3, (n * m - 4 * C - 2 * V - 3 * H3) // 2)
                for H in range(0, Hmax + 1):
                    yield (n, m, H3, C, H, V)


def cadena(v, m, excluir):
    """Reduce v hasta la base. Devuelve (pasos, vector de la base)."""
    pasos = []
    while v[0] > 2 * m + 3:
        paso, v = reducir(v)
        assert nu.en_region(v, h3), ('reducido fuera de mi región', v)
        assert v not in excluir, ('la cadena llega a un excluido', v)
        pasos.append(paso)
    return pasos, v


def clave(v):
    """Un entero por vector: así la primera lectura cabe en poca memoria."""
    n, m, H3, C, H, V = v
    return ((((n * 64 + m) * 1024 + H3) * 1024 + C) * 4096 + H) * 1024 + V


def main(m, archivo, nmax, muestra, excluir, semilla=9):
    """Dos lecturas del archivo. La primera guarda solo las claves de los testigos con
    n >= 2m + 1. La segunda guarda las líneas que usa la muestra."""
    t0 = time.time()
    excluir = set(excluir)
    piso = 2 * m + 1          # el Lema 3 baja a n - k >= 2m + 1
    claves = set()
    with gzip.open(archivo, 'rt') as f:
        for linea in f:
            cab = linea.split(';', 1)[0]
            v = tuple(int(x) for x in cab.split(','))
            if v[0] >= piso:
                claves.add(clave(v))
    print(f'm={m}: {len(claves)} testigos de la base con n >= {piso} ({time.time() - t0:.0f} s)', flush=True)
    rng = random.Random(semilla)
    total, filas_n, pedidos = 0, [], []
    for n in range(2 * m + 4, nmax + 1):
        t1 = time.time()
        R = list(vectores(n, m))
        llegadas = Counter()
        for v in R:
            assert nu.en_region(v, h3), v
            _, b = cadena(v, m, excluir)
            assert clave(b) in claves, ('sin testigo en la base', v, b)
            llegadas[b[0]] += 1
        elegidos = R if muestra == 0 or muestra >= len(R) else rng.sample(R, muestra)
        for v in elegidos:
            pasos, b = cadena(v, m, excluir)
            pedidos.append((v, pasos, b))
        total += len(R)
        filas_n.append((n, len(R), dict(sorted(llegadas.items())), len(elegidos), time.time() - t1))
        print(f'cadenas m={m} n={n}: {len(R)} vectores; todos bajan a un vector de la base con testigo '
              f'({time.time() - t1:.0f} s)', flush=True)
    usados = {b for _, _, b in pedidos}
    lineas = {}
    with gzip.open(archivo, 'rt') as f:
        for linea in f:
            cab = linea.split(';', 1)[0]
            v = tuple(int(x) for x in cab.split(','))
            if v in usados:
                lineas[v] = linea
    base_ok = set()
    for v, pasos, b in pedidos:
        cab, *filas = lineas[b].strip().split(';')
        grilla = [[nu.DE_ENTERO[int(c)] for c in fila] for fila in filas]
        if b not in base_ok:
            nu.verifica(b[0], m, grilla, b)
            base_ok.add(b)
        for paso in reversed(pasos):
            grilla = [list(BLOQUES[paso]) + fila for fila in grilla]
        nu.verifica(v[0], m, grilla, v)
    for n, tam, llegadas, elegidos, seg in filas_n:
        print(f'm={m} n={n}: {tam} vectores; todos bajan a un vector de la base con testigo '
              f'(llegan a n = {llegadas}); {elegidos} cuadrículas armadas '
              f'y controladas ({seg:.0f} s)', flush=True)
    print(f'm={m}, {2 * m + 4} <= n <= {nmax}: {total} vectores con cadena a la base; {len(pedidos)} cuadrículas '
          f'controladas; {len(base_ok)} testigos de la base controlados; ninguna cadena pasa por '
          f'{sorted(excluir)} ({time.time() - t0:.0f} s)', flush=True)


if __name__ == '__main__':
    m, archivo, nmax, muestra = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    excl = [tuple(int(x) for x in a.split(',')) for a in sys.argv[5:]]
    main(m, archivo, nmax, muestra, excl)
