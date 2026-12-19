#!/usr/bin/env python3
"""Control del dato de 9 y 10 puntos de la Pregunta G1 de DOMINANCIA_DE_UN_LADO.md, §6.
Ningún humano revisó este archivo.

Comprueba casos. No prueba ningún enunciado general.

Forma pura de G1: sea z un punto de grado 1 distinto del más pesado.
Si el orden puro del sistema entero no admite pila de un lado, el del sistema sin z tampoco.

Parte 1. 9 puntos. Lee la lista de 9 puntos y se queda con los sistemas sin pila en el orden puro.
         Quita cada punto de grado 0, 1 o 2 distinto del más pesado y mira si el resto admite pila.
Parte 2. 10 puntos. Arma los sistemas de la Proposición 3: un sistema malo de 9 puntos
         más un punto más pesado con pares libres disjuntos. Hace lo mismo.

Uso: python3 -B control_g1_listas.py lista9
"""
import itertools
import sys
import time
from collections import Counter

import control_dominancia_un_lado as un_lado
from control_m_diez import con_punto, emparejamientos

MODO = "uno"


def sin_punto(rectas, z):
    return sorted(tuple(x if x < z else x - 1 for x in t) for t in rectas if z not in t)


def cuenta(rectas, n, res):
    """Suma a res, por grado, si el sistema sin z admite pila. z recorre los puntos distintos del más pesado."""
    for z in range(n - 1):
        grado = sum(1 for t in rectas if z in t)
        if grado > 2:
            continue
        bueno = un_lado.admite(list(range(n - 1)), sin_punto(rectas, z), MODO)
        res[(grado, bueno)] += 1


if __name__ == "__main__":
    t0 = time.time()
    print("Control del dato de 9 y 10 puntos de la Pregunta G1. Ningún humano revisó este archivo.")
    lista = [list(s) for s in un_lado.lee(sys.argv[1])]
    malos = [s for s in lista if not un_lado.admite(list(range(9)), s, MODO)]
    print(f"Sistemas leídos: {len(lista)}. Sin pila en el orden puro: {len(malos)}.")
    nueve = Counter()
    for s in malos:
        cuenta(s, 9, nueve)
    for grado in (0, 1, 2):
        print(f"Parte 1. 9 puntos, grado {grado}. Pares de sistema y punto: {nueve[(grado, True)] + nueve[(grado, False)]}. "
              f"El sistema sin el punto admite pila: {nueve[(grado, True)]}.", flush=True)
    diez = Counter()
    sistemas = 0
    for s in malos:
        cubiertos = set()
        for t in s:
            cubiertos |= set(itertools.combinations(t, 2))
        libres = [p for p in itertools.combinations(range(9), 2) if p not in cubiertos]
        for pares in emparejamientos(libres):
            sistemas += 1
            cuenta(con_punto(s, 9, pares), 10, diez)
    print(f"Parte 2. Sistemas de 10 puntos: {sistemas}.")
    for grado in (0, 1, 2):
        print(f"Parte 2. 10 puntos, grado {grado}. Pares de sistema y punto: {diez[(grado, True)] + diez[(grado, False)]}. "
              f"El sistema sin el punto admite pila: {diez[(grado, True)]}.")
    bien = (len(lista) == 12651 and len(malos) == 1920 and sistemas == 64678
            and dict(nueve) == {(0, False): 15, (1, False): 114, (2, True): 2832, (2, False): 117}
            and dict(diez) == {(0, False): 492, (1, False): 5760, (2, True): 42658, (2, False): 16182})
    print(f"Tiempo: {time.time() - t0:.0f} s")
    print("RESULTADO: " + ("todo coincide con la nota." if bien else "NO COINCIDE."))
