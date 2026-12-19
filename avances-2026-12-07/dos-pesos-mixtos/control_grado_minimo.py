#!/usr/bin/env python3
"""Control del dato de la Pregunta D2 de DOMINANCIA_DE_UN_LADO.md, §8. Ningún humano revisó este archivo.

Comprueba casos. No prueba ningún enunciado general.

Pregunta D2: ¿todo punto de un sistema malo mínimo está en dos ternas o más?
Un sistema es malo mínimo si su orden puro no admite pila de un lado y el de su prefijo anterior sí.

Parte 1. Lee las listas de 7 y de 9 puntos. Se queda con los sistemas malos mínimos.
         Cuenta el grado mínimo y el grado del punto más pesado.
Parte 2. Cinco sistemas de 11 puntos de la exploración. Comprueba que son malos mínimos y cuenta lo mismo.

Uso: python3 -B control_grado_minimo.py lista7 lista9
"""
import sys
import time
from collections import Counter

import control_dominancia_un_lado as un_lado

ONCE = """039 05a 068 128 135 147 19a 249 256 27a 38a 46a 589 679
018 024 039 05a 135 19a 26a 279 38a 469 47a 567 589
019 038 046 05a 128 135 17a 237 256 29a 349 36a 48a 579 689
013 028 049 06a 15a 179 246 29a 359 37a 48a 567 689
012 037 048 06a 138 145 19a 239 246 257 28a 35a 47a 589 679"""


def malo_minimo(rectas, n):
    if un_lado.admite(list(range(n)), rectas, "uno"):
        return False
    return bool(un_lado.admite(list(range(n - 1)), [t for t in rectas if n - 1 not in t], "uno"))


def grados(rectas, n):
    return [sum(1 for t in rectas if x in t) for x in range(n)]


if __name__ == "__main__":
    t0 = time.time()
    print("Control del dato de la Pregunta D2. Ningún humano revisó este archivo.")
    cuenta = {}
    for n, archivo in ((7, sys.argv[1]), (9, sys.argv[2])):
        minimos = [list(s) for s in un_lado.lee(archivo) if malo_minimo(list(s), n)]
        minimo = Counter(min(grados(s, n)) for s in minimos)
        cima = Counter(grados(s, n)[n - 1] for s in minimos)
        cuenta[n] = (len(minimos), sorted(minimo.items()), sorted(cima.items()))
        print(f"Parte 1. Sistemas malos mínimos de {n} puntos: {len(minimos)}. "
              f"Grado mínimo, con su cantidad de sistemas: {sorted(minimo.items())}. Grado de la cima: {sorted(cima.items())}.", flush=True)
    once = [[tuple(int(c, 16) for c in t) for t in linea.split()] for linea in ONCE.splitlines()]
    son = [malo_minimo(s, 11) for s in once]
    minimo = Counter(min(grados(s, 11)) for s in once)
    cima = Counter(grados(s, 11)[10] for s in once)
    print(f"Parte 2. Sistemas de 11 puntos: {len(once)}. Malos mínimos: {sum(son)}. "
          f"Grado mínimo: {sorted(minimo.items())}. Grado de la cima: {sorted(cima.items())}.")
    bien = (cuenta == {7: (6, [(2, 3), (3, 3)], [(3, 6)]), 9: (1674, [(2, 1146), (3, 506), (4, 22)], [(4, 1674)])}
            and all(son) and sorted(minimo.items()) == [(3, 5)] and sorted(cima.items()) == [(5, 5)])
    print(f"Tiempo: {time.time() - t0:.0f} s")
    print("RESULTADO: " + ("todo coincide con la nota." if bien else "NO COINCIDE."))
