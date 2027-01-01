#!/usr/bin/env python3
"""Control de la prueba dirigida de la Pregunta D2 con 10 puntos (DOMINANCIA_DE_UN_LADO.md, §8). Ningún humano revisó este archivo.

Comprueba casos. No prueba ningún enunciado general.

Lee la lista de 9 puntos. Se queda con los sistemas sin pila de un lado en el orden puro.
Sea k el tamaño del primer prefijo malo de cada uno: 7 o 9.
Parte 1. Inserta un punto aislado z con rótulo p < k. Los rótulos desde p suben en 1.
Parte 2. Inserta un punto z con rótulo p < k y una sola terna {z, a, b}, con a y b no colineales.
La forma equivalente de D2 predice sistemas con pila. El control cuenta los que no la tienen.

Uso: python3 -B control_d2_diez.py lista9 procesos
"""
import itertools
import sys
import time
from multiprocessing import Pool

import control_dominancia_un_lado as un_lado

ESPERADO = (1920, 1674, 16788, 0, 137097, 0)


def clasifica(s):
    """None si el sistema de 9 puntos tiene pila. Si no, el sistema y el tamaño de su primer prefijo malo."""
    s = list(s)
    if un_lado.admite(list(range(9)), s, "uno"):
        return None
    for k in range(3, 10):
        if not un_lado.admite(list(range(k)), [r for r in s if max(r) < k], "uno"):
            return (tuple(s), k)


def con_pila(t):
    return bool(un_lado.admite(list(range(10)), list(t), "uno"))


def inserta(s, p, terna):
    """El sistema de 10 puntos con un punto nuevo de rótulo p. terna = None o los otros dos puntos de su terna."""
    def sube(x):
        return x if x < p else x + 1
    t = [tuple(sube(x) for x in r) for r in s]
    if terna:
        t.append(tuple(sorted((p, sube(terna[0]), sube(terna[1])))))
    return tuple(sorted(t))


if __name__ == "__main__":
    archivo, procesos = sys.argv[1], int(sys.argv[2])
    t0 = time.time()
    print("Control de la prueba dirigida de la Pregunta D2 con 10 puntos. Ningún humano revisó este archivo.")
    lista = [tuple(s) for s in un_lado.lee(archivo)]
    with Pool(procesos) as pool:
        malos = [x for x in pool.imap_unordered(clasifica, lista, chunksize=16) if x]
        tamanos = sorted(set(k for _, k in malos))
        minimos = sum(1 for _, k in malos if k == 9)
        print(f"Sistemas de 9 puntos sin pila: {len(malos)}. Tamaños del primer prefijo malo: {tamanos}. Malos mínimos: {minimos}.", flush=True)
        aislado = set()
        grado_uno = set()
        for s, k in malos:
            juntos = set()
            for r in s:
                juntos.update(itertools.combinations(r, 2))
            for p in range(k):
                aislado.add(inserta(s, p, None))
                for par in itertools.combinations(range(9), 2):
                    if par not in juntos:
                        grado_uno.add(inserta(s, p, par))
        aislado, grado_uno = sorted(aislado), sorted(grado_uno)
        sin_1 = sum(1 for ok in pool.imap_unordered(con_pila, aislado, chunksize=16) if not ok)
        print(f"Parte 1. Sistemas de 10 puntos con el punto nuevo aislado: {len(aislado)}. Sin pila de un lado: {sin_1}.", flush=True)
        sin_2 = sum(1 for ok in pool.imap_unordered(con_pila, grado_uno, chunksize=16) if not ok)
        print(f"Parte 2. Sistemas de 10 puntos con el punto nuevo en una terna: {len(grado_uno)}. Sin pila de un lado: {sin_2}.", flush=True)
    print(f"Tiempo: {time.time() - t0:.0f} s")
    bien = (len(malos), minimos, len(aislado), sin_1, len(grado_uno), sin_2) == ESPERADO and tamanos == [7, 9]
    print("RESULTADO: " + ("todo coincide con la nota." if bien else "NO COINCIDE."))
