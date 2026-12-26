"""Paso inductivo del Teorema 4 sobre la base por bloques, con mi código.

Lee el archivo gzip de testigos de segmentos/bloques.py (fuera del repo). Para cada n
con 2m + 4 <= n <= nmax:
  1. Recorre R_m(n) con mi enumeración. Aplica mi Lema 3 hasta llegar a n <= 2m + 3.
     Controla que cada reducido esté en mi región, que no sea un excluido y que su
     vector final tenga testigo.
  2. En una muestra al azar arma la cuadrícula: el testigo de la base y, a su izquierda,
     los bloques del Lema 2. Controla cada cuadrícula con nucleo.verifica y su conteo.
     También controla el testigo de la base.
No usa código de segmentos/. Lee el archivo dos veces: la primera guarda solo claves,
en un arreglo ordenado. La muestra es uniforme, por reservorio.
Con la palabra X, sigue la prueba del Teorema 4 con m = 12: salta los vectores que
descarta el Lema 6 (el conjunto X) y exige que ningún reducido quede en X (Lema 8).

Uso: python3 induccion_testigos.py m testigos.gz nmax muestra [X] [n,m,H3,C,H,V ...]
  muestra = 0 arma todas las cuadrículas. Los vectores dados quedan excluidos de la base.
"""
import gzip
import random
import sys
import time
from array import array
from collections import Counter

import numpy as np

import nucleo as nu

h3 = nu.h3_por_tabla()      # una tabla por (n, m); da lo mismo que nu.h3max_dp
BLOQUES = {'terna': [nu.DW, nu.W_, nu.CERO], 'par': [nu.W_, nu.CERO], 'cero': [nu.CERO]}


def reducir(v):
    """Regla del Lema 3."""
    n, m, H3, C, H, V = v
    if H3 >= m + 1:
        return 'terna', (n - 3, m, H3 - m, C, H, V)
    if H >= m:
        return 'par', (n - 2, m, H3, C, H - m, V)
    return 'cero', (n - 1, m, H3, C, H, V)


def cadena(v, m, excluir, con_X=False):
    """Reduce v hasta la base. Devuelve (pasos, vector de la base).
    Con con_X, exige que ningún reducido esté en X (Lema 8)."""
    pasos = []
    while v[0] > 2 * m + 3:
        paso, v = reducir(v)
        assert nu.en_region(v, h3), ('reducido fuera de mi región', v)
        assert v not in excluir, ('la cadena llega a un excluido', v)
        if con_X:
            assert not nu.lema6(v), ('Lema 8: un reducido queda en X', v)
        pasos.append(paso)
    return pasos, v


def main(m, archivo, nmax, muestra, excluir, con_X=False, semilla=9):
    """Dos lecturas del archivo. La primera guarda solo las claves de los testigos con
    n >= 2m + 1. La segunda guarda las líneas que usa la muestra."""
    t0 = time.time()
    excluir = set(excluir)
    piso = 2 * m + 1          # el Lema 3 baja a n - k >= 2m + 1
    arr = array('q')
    with gzip.open(archivo, 'rt') as f:
        for linea in f:
            cab = linea.split(';', 1)[0]
            v = tuple(int(x) for x in cab.split(','))
            if v[0] >= piso:
                arr.append(nu.clave(v))
    claves = np.frombuffer(arr, dtype=np.int64).copy()
    del arr
    claves.sort()                       # ordenado; los repetidos no molestan a searchsorted
    print(f'm={m}: {len(claves)} testigos de la base con n >= {piso} ({time.time() - t0:.0f} s)', flush=True)
    rng = random.Random(semilla)
    total, total_X, filas_n, pedidos = 0, 0, [], []
    sin_testigo, cadenas_sin = set(), 0
    for n in range(2 * m + 4, nmax + 1):
        t1 = time.time()
        llegadas, finales, elegidos = Counter(), array('q'), []
        cuenta, en_X = 0, 0
        for v in nu.region_iter(n, m, h3):
            if con_X and nu.lema6(v):
                en_X += 1
                continue
            _, b = cadena(v, m, excluir, con_X)
            finales.append(nu.clave(b))
            llegadas[b[0]] += 1
            cuenta += 1
            if muestra == 0 or len(elegidos) < muestra:
                elegidos.append(v)
            else:
                j = rng.randrange(cuenta)
                if j < muestra:
                    elegidos[j] = v
        F = np.frombuffer(finales, dtype=np.int64)
        p = np.searchsorted(claves, F)      # búsqueda binaria: poca memoria
        np.minimum(p, len(claves) - 1, out=p)
        sin = F[claves[p] != F]
        del p
        cadenas_sin += len(sin)
        sin_testigo |= {nu.de_clave(k) for k in np.unique(sin)}
        for v in elegidos:
            pasos, b = cadena(v, m, excluir, con_X)
            pedidos.append((v, pasos, b))
        total += cuenta
        total_X += en_X
        filas_n.append((n, cuenta, en_X, dict(sorted(llegadas.items())), len(elegidos), time.time() - t1, len(sin)))
        print(f'cadenas m={m} n={n}: {cuenta} vectores' + (f' fuera de X, {en_X} en X' if con_X else '') +
              (f'; todos bajan a un vector de la base con testigo' if len(sin) == 0 else
               f'; {len(sin)} bajan a un vector de la base sin testigo') +
              f' ({time.time() - t1:.0f} s)', flush=True)
    usados = {b for _, _, b in pedidos}
    lineas = {}
    with gzip.open(archivo, 'rt') as f:
        for linea in f:
            cab = linea.split(';', 1)[0]
            v = tuple(int(x) for x in cab.split(','))
            if v in usados:
                lineas[v] = linea
    base_ok, sin_linea = set(), 0
    for v, pasos, b in pedidos:
        if b not in lineas:
            sin_linea += 1
            continue
        cab, *filas = lineas[b].strip().split(';')
        grilla = [[nu.DE_ENTERO[int(c)] for c in fila] for fila in filas]
        if b not in base_ok:
            nu.verifica(b[0], m, grilla, b)
            base_ok.add(b)
        for paso in reversed(pasos):
            grilla = [list(BLOQUES[paso]) + fila for fila in grilla]
        nu.verifica(v[0], m, grilla, v)
    for n, tam, en_X, llegadas, elegidos, seg, sin in filas_n:
        print(f'm={m} n={n}: {tam} vectores' + (f' fuera de X ({en_X} en X)' if con_X else '') +
              (f'; todos bajan a un vector de la base con testigo' if sin == 0 else
               f'; {sin} bajan a un vector de la base sin testigo') +
              f' (llegan a n = {llegadas}); {elegidos} cuadrículas armadas '
              f'y controladas ({seg:.0f} s)', flush=True)
    print(f'm={m}, {2 * m + 4} <= n <= {nmax}: {total} vectores con cadena a la base' +
          (f', fuera de X; {total_X} vectores en X; ningún reducido queda en X' if con_X else '') +
          f'; {len(pedidos) - sin_linea} cuadrículas controladas; {len(base_ok)} testigos de la base controlados; '
          f'ninguna cadena pasa por {sorted(excluir)} ({time.time() - t0:.0f} s)', flush=True)
    if cadenas_sin:
        print(f'm={m}: {cadenas_sin} cadenas llegan a {len(sin_testigo)} vectores de la base sin testigo en '
              f'este archivo: {sorted(sin_testigo)}; {sin_linea} de la muestra no se armaron', flush=True)
    else:
        print(f'm={m}: cada cadena llega a un vector de la base con testigo', flush=True)


if __name__ == '__main__':
    m, archivo, nmax, muestra = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    resto = sys.argv[5:]
    con_X = bool(resto) and resto[0] == 'X'
    if con_X:
        resto = resto[1:]
    excl = [tuple(int(x) for x in a.split(',')) for a in resto]
    main(m, archivo, nmax, muestra, excl, con_X)
