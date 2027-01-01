#!/usr/bin/env python3
"""Control de ONCE_PUNTOS_POR_CAPAS.md: ejemplos y una muestra. Ningún humano revisó este archivo.

Comprueba casos. No prueba ningún enunciado general.

Uso: python3 -B control_once_ejemplos.py procesos [muestra]

Usa la búsqueda de pilas de control_dominancia_un_lado.py, con la pila de un lado.
No usa el programa de capas ni sus listas. Las ternas van en hexadecimal: 05a es {0, 5, 10}.

Parte 1. Contraejemplo a la Conjetura M, con 11 puntos. El sistema S1 es malo mínimo.
         El orden con último punto 9 no admite pila. La conjetura decía que sí.
Parte 2. Otro contraejemplo, S2: falla el último punto 7.
Parte 3. Las tres palabras de arriba no deciden. El sistema S3 es malo mínimo.
         El sistema formado solo por sus ternas que pasan por 8, 9 o 10 es bueno.
Parte 4 (optativa). Muestra de sistemas malos mínimos de 11 puntos que dio el programa de capas.
         Para cada uno comprueba: es malo; es bueno sin su punto más pesado; el punto más pesado
         está en 5 ternas; todo punto está en 2 ternas o más.
"""
import sys
import time
from multiprocessing import Pool

import control_dominancia_un_lado as un_lado

N = 11
S1 = "018 348 129 369 479 589 09a 13a 28a 45a 67a"
S2 = "367 457 068 178 248 358 019 279 469 07a 16a 25a 34a 89a"
S3 = "017 678 129 379 469 589 09a 18a 27a 36a 45a"


def lee(texto):
    return tuple(sorted(tuple(sorted(int(ch, 16) for ch in t)) for t in texto.split()))


def bueno(rectas, n):
    return un_lado.admite(list(range(n)), rectas, "uno")


def prefijo(rectas, n):
    """El sistema sin el punto n - 1."""
    return tuple(t for t in rectas if max(t) < n - 1)


def sube(rectas, f, n):
    """El punto f pasa a ser el más pesado. Los demás conservan su orden."""
    cambio = {x: (n - 1 if x == f else (x - 1 if x > f else x)) for x in range(n)}
    return tuple(sorted(tuple(sorted(cambio[x] for x in t)) for t in rectas))


def tarea_ultimo(args):
    rectas, f = args
    return f, un_lado.admite(un_lado.con_ultimo(N, f), rectas, "uno")


def tarea_muestra(texto):
    s = lee(texto)
    grado = [sum(1 for t in s if x in t) for x in range(N)]
    return (not bueno(s, N), bueno(prefijo(s, N), N - 1), grado[N - 1] == 5, min(grado) >= 2)


def ejemplo(nombre, texto, falla, pool):
    s = lee(texto)
    malo = not bueno(s, N)
    pre = bueno(prefijo(s, N), N - 1)
    ultimos = sorted(f for f, r in pool.map(tarea_ultimo, [(s, f) for f in range(N - 1)]) if r)
    arriba = sube(s, falla, N)
    arriba_malo = not bueno(arriba, N)
    arriba_pre = bueno(prefijo(arriba, N), N - 1)
    print("%s = %s" % (nombre, texto))
    print("   orden puro sin pila: %s. Prefijo de 10 puntos con pila: %s." % (malo, pre))
    print("   últimos puntos con pila: %s. La Conjetura M predice 0 a 9." % ultimos)
    print("   con el punto %d rotulado como el más pesado: sin pila: %s; su prefijo de 10 puntos con pila: %s."
          % (falla, arriba_malo, arriba_pre))
    esperado = [f for f in range(N - 1) if f != falla]
    return malo and pre and ultimos == esperado and arriba_malo and arriba_pre


def main():
    procesos = int(sys.argv[1])
    t0 = time.time()
    print("Control de ONCE_PUNTOS_POR_CAPAS.md: ejemplos y muestra. Ningún humano revisó este archivo.")
    fallas = 0
    with Pool(procesos) as pool:
        print("Parte 1.")
        fallas += not ejemplo("S1", S1, 9, pool)
        print("Parte 2.")
        fallas += not ejemplo("S2", S2, 7, pool)
        print("Parte 3.")
        s3 = lee(S3)
        ventana = tuple(t for t in s3 if max(t) >= N - 3)
        a, b, c = not bueno(s3, N), bueno(prefijo(s3, N), N - 1), bueno(ventana, N)
        print("S3 = %s" % S3)
        print("   orden puro sin pila: %s. Prefijo de 10 puntos con pila: %s." % (a, b))
        print("   sistema con solo las ternas por 8, 9 o 10 (%d ternas): con pila: %s." % (len(ventana), c))
        fallas += not (a and b and c)
        if len(sys.argv) > 2:
            lineas = [l for l in open(sys.argv[2]) if l.split()]
            res = pool.map(tarea_muestra, lineas, chunksize=1)
            print("Parte 4. Muestra: %d sistemas. Sin pila: %d. Prefijo de 10 puntos con pila: %d. Cima llena: %d. Grado mínimo 2 o más: %d."
                  % (len(res), sum(r[0] for r in res), sum(r[1] for r in res), sum(r[2] for r in res), sum(r[3] for r in res)))
            fallas += sum(1 for r in res if not all(r))
    print("Fallas: %d." % fallas)
    print("Tiempo: %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
