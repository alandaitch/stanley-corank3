# definiciones.py
# Compara las tres escrituras del revisor:
# - definicion literal con conjuntos (nucleo.py),
# - busqueda con poda en Python (nucleo.py),
# - motor de C++ (validar.cpp): se comparan las cuentas del registro.
# Comprueba la inversion y los ejemplos a mano de la nota.
# Uso: python3 -B definiciones.py [mmax_literal] [mmax_rapido]

import random
import sys
from itertools import permutations

from nucleo import (bloques, continuaciones, continuaciones_literal, emparejamientos,
                    gale, gale_m, leer, prefijos, sirve, texto, transicion, viva)


def mask(X):
    r = 0
    for z in X:
        r |= 1 << z
    return r


def parte_gale():
    rnd = random.Random(20261222)
    n = 0
    for _ in range(200000):
        X = set(z for z in range(10) if rnd.random() < 0.4)
        Y = set(z for z in range(10) if rnd.random() < 0.4)
        a = gale(X, Y)
        b = gale_m(mask(X), mask(Y))
        # tercera forma: ordenar y comparar letra por letra desde arriba
        xs = sorted(X, reverse=True)
        ys = sorted(Y, reverse=True)
        c = len(xs) <= len(ys) and all(xs[i] <= ys[i] for i in range(len(xs)))
        assert a == b == c, (X, Y, a, b, c)
        n += 1
    print("orden de Gale: %d pares al azar, tres formas, sin diferencias" % n)


def parte_cuentas(mlit, mrap):
    print("m | pares (D, palabra nueva) | vivos | continuaciones | forma")
    for m in range(1, mrap + 1):
        pares = vivos = conts = 0
        for pv in emparejamientos(range(m)):
            for D in permutations(bloques(m, pv)):
                D = list(D)
                for pn in emparejamientos(range(m + 1)):
                    cs = continuaciones(D, m + 1, pn)
                    if m <= mlit:
                        cl = continuaciones_literal(D, m + 1, pn)
                        assert sorted(map(texto, cs)) == sorted(map(texto, cl)), (D, pn)
                    pares += 1
                    vivos += 1 if cs else 0
                    conts += len(cs)
        print("%d | %d | %d | %d | %s" % (m, pares, vivos, conts,
                                           "literal y poda" if m <= mlit else "poda"))
        sys.stdout.flush()


def parte_inversion(mmax):
    n = 0
    for m in range(1, mmax + 1):
        for pv in emparejamientos(range(m)):
            for D in permutations(bloques(m, pv)):
                D = list(D)
                for pn in emparejamientos(range(m + 1)):
                    for E in permutations(bloques(m + 1, pn)):
                        E = list(E)
                        a = transicion(D, E, m)
                        b = transicion(D[::-1], E[::-1], m)
                        assert a == b
                        n += 1
    print("inversion: %d pares (D, E) hasta %d letras viejas, sin diferencias" % (n, mmax))


def parte_ejemplos():
    # Ejemplo a mano del limite (d): 0 [1 5] 3 4 [2 6] sigue en 5 [1 2] 6 7 [3 4] 0.
    B = leer("0 [1 5] 3 4 [2 6]")
    E = leer("5 [1 2] 6 7 [3 4] 0")
    assert transicion(B, E, 7)
    print("limite (d): 0 [1 5] 3 4 [2 6] -> 5 [1 2] 6 7 [3 4] 0 vale (literal)")
    # La misma sin el 0 es [0 4] 2 3 [1 5] con la cima {0,1},{2,3}: muerta.
    B = leer("[0 4] 2 3 [1 5]")
    assert not continuaciones_literal(B, 7, [(0, 1), (2, 3)])
    print("limite (d): [0 4] 2 3 [1 5] no tiene continuacion con la cima {0,1},{2,3} (literal)")
    # Ejemplo de c=11, a mano: C -> B.
    C = leer("[0 8] 1 3 5 6 7 2 4")
    Bc = leer("[6 7] 0 1 3 4 8 9 [2 5]")
    assert transicion(C, Bc, 9)
    print("dato de c=11: [0 8] 1 3 5 6 7 2 4 -> [6 7] 0 1 3 4 8 9 [2 5] vale (literal)")


if __name__ == "__main__":
    mlit = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    mrap = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    parte_gale()
    parte_cuentas(mlit, mrap)
    parte_inversion(3)
    parte_ejemplos()
    print("fin")
