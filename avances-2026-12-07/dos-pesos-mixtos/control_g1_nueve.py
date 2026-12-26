#!/usr/bin/env python3
"""Control del dato directo de la Pregunta G1 con 9 puntos (DOMINANCIA_DE_UN_LADO.md, §6). Ningún humano revisó este archivo.

Comprueba casos. No prueba ningún enunciado general.

Recorre todos los sistemas de ternas rotulados de n puntos con algún punto en exactamente una terna.
Para cada punto z de grado 1 compara dos conjuntos: los últimos puntos buenos del sistema sin z
y los del sistema entero. Cuenta los pares de sistema y punto que pierden algún último punto bueno.
No lee ninguna lista. Lee los sistemas de a lotes para no llenar la memoria.

Uso: python3 -u -B control_g1_nueve.py n procesos
Con n = 8 tarda un minuto. Con n = 9 tarda más de una hora con 3 procesos.
"""
import itertools
import sys
import time
from multiprocessing import Pool

import control_dominancia_un_lado as un_lado

MODO = "uno"
# n: (sistemas con algún punto de grado 1, pares de sistema y punto, pares que pierden un último punto bueno)
ESPERADO = {8: (184296, 424368, 0), 9: (13759459, 25726932, 0)}
MEMO = {}


def buenos_sin_z(sin_z, m):
    clave = (m, sin_z)
    if clave not in MEMO:
        if len(MEMO) > 400000:
            MEMO.clear()
        MEMO[clave] = tuple(un_lado.ultimos_buenos(list(sin_z), m, MODO))
    return MEMO[clave]


def tarea(args):
    n, lote = args
    pares = pierden = 0
    ejemplos = []
    for s in lote:
        enteros = None
        for z in range(n):
            if sum(1 for r in s if z in r) != 1:
                continue
            if enteros is None:
                enteros = set(un_lado.ultimos_buenos(list(s), n, MODO))
            sin_z = tuple(sorted(tuple(x if x < z else x - 1 for x in r) for r in s if z not in r))
            pares += 1
            perdidos = [f for f in buenos_sin_z(sin_z, n - 1) if (f if f < z else f + 1) not in enteros]
            if perdidos:
                pierden += 1
                ejemplos.append((un_lado.texto(list(s)), z, perdidos))
    return pares, pierden, ejemplos


def lotes(n):
    actual = []
    for s in un_lado.todos_los_sistemas(n):
        grados = [0] * n
        for r in s:
            for x in r:
                grados[x] += 1
        if 1 in grados:
            actual.append(tuple(s))
            if len(actual) == 400:
                yield (n, actual)
                actual = []
    if actual:
        yield (n, actual)


if __name__ == "__main__":
    n, procesos = int(sys.argv[1]), int(sys.argv[2])
    t0 = time.time()
    print("Control del dato directo de la Pregunta G1. Ningún humano revisó este archivo.")
    print(f"Puntos: {n}. Pila de un lado. Procesos: {procesos}.", flush=True)
    sistemas = pares = pierden = 0
    fuente = lotes(n)
    with Pool(procesos) as pool:
        while True:
            tanda = list(itertools.islice(fuente, 2500))      # 2500 lotes de 400 sistemas
            if not tanda:
                break
            for pa, pi, ejemplos in pool.imap_unordered(tarea, tanda):
                pares += pa
                pierden += pi
                for e in ejemplos:
                    print("PIERDE", e, flush=True)
            sistemas += sum(len(t[1]) for t in tanda)
            print(f"  avance: {sistemas} sistemas, {pares} pares, {pierden} que pierden. {time.time() - t0:.0f} s", flush=True)
    print(f"Sistemas de {n} puntos con algún punto de grado 1: {sistemas}.")
    print(f"Pares de sistema y punto de grado 1: {pares}. Pierden algún último punto bueno: {pierden}.")
    print(f"Tiempo: {time.time() - t0:.0f} s")
    bien = n in ESPERADO and (sistemas, pares, pierden) == ESPERADO[n]
    print("RESULTADO: " + ("todo coincide con la nota." if bien else "NO COINCIDE."))
