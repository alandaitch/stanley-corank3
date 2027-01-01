"""Dos sucesiones de palabras de nueve letras con sueltas y sin cadena.

Control de SUELTAS_SIN_GEOMETRIA.md. Recorre todas las disposiciones. No hay prueba general.
Parte 1: dominancia de un lado. Parte 2: pesos casi iguales, con los cortes de la definicion.
Parte 3: la sucesion de la parte 1 con pesos casi iguales al azar (muestra).
Parte 4: las dos sucesiones violan la regla geometrica de las parejas.
Parte 5: sin la palabra de arriba las dos tienen cadena.
"""
import bisect
import itertools
import random
import re

A = ["0 (1 6)(2 7)(3 8)(4 5)", "(0 5) 1 2 3 4 (6 7)", "(0 6)(1 5)(2 3) 4", "0 1 (2 4)(3 5)"]
C = ["0 (1 6)(2 7)(3 8)(4 5)", "(0 7)(1 2)(3 6) 4 5", "0 (1 4)(2 3)(5 6)",
     "(0 4)(1 3) 2 5", "0 (1 2)(3 4)", "(0 1) 2 3"]
DESVIOS = [2130706523, 2147352643, 2147418177, 2147450931, 2147467334,
           2147475538, 2147479554, 2147481671, 2147482689]
BASE = 10 ** 13


def leer(texto):
    bloques = []
    for m in re.finditer(r"\((\d) (\d)\)|(\d)", texto):
        bloques.append((int(m[1]), int(m[2])) if m[1] else (int(m[3]),))
    return bloques


def domina(x, y):
    """True si y <= x en el orden de Gale, con tamanos iguales."""
    return all(b <= a for a, b in zip(sorted(x), sorted(y)))


def prefijos(orden):
    r, s = {0: ()}, ()
    for b in orden:
        s += b
        r[len(s)] = s
    return r


def paso_dominancia(nueva, vieja, g):
    for k, p in vieja.items():
        if k in nueva and domina(nueva[k], p):
            continue
        if k + 1 in nueva and domina(p + (g,), nueva[k + 1]):
            continue
        return False
    return True


def cortes(orden, w):
    r = [0]
    for b in orden:
        r.append(r[-1] + sum(w[x] for x in b))
    return r


def paso_pesos(nueva, vieja, g):
    for c in vieja:
        j = bisect.bisect_left(nueva, c)
        if j == len(nueva) or nueva[j] > c + g:
            return False
    return True


def recorrer(palabras, forma, paso, centro):
    """Disposiciones alcanzables, de la palabra mas larga a la mas corta."""
    vivas = [forma(o) for o in itertools.permutations(leer(palabras[0]))]
    cuenta = []
    for t in palabras[1:]:
        todas = [forma(o) for o in itertools.permutations(leer(t))]
        g = centro(sum(len(b) for b in leer(t)))
        vivas = [v for v in todas if any(paso(n, v, g) for n in vivas)]
        cuenta.append((len(vivas), len(todas)))
    return cuenta


def main():
    for lista in (A, C):
        for i, t in enumerate(lista):
            b = leer(t)
            assert sorted(x for q in b for x in q) == list(range(9 - i))
            assert any(len(q) == 1 for q in b)
    r = recorrer(A, prefijos, paso_dominancia, lambda n: n)
    print("parte 1, dominancia, sucesion A, alcanzables:", r)
    assert r[-1][0] == 0
    w = [BASE + d for d in DESVIOS]
    r = recorrer(C, lambda o: cortes(o, w), paso_pesos, lambda n: w[n])
    print("parte 2, pesos casi iguales, sucesion B, alcanzables:", r)
    assert r[-1][0] == 0
    rng = random.Random(20261220)
    vacias = 0
    for _ in range(300):
        v = sorted(BASE + rng.randrange(1, 10 ** 9) for _ in range(9))
        vacias += recorrer(A, lambda o: cortes(o, v), paso_pesos, lambda n: v[n])[-1][0] == 0
    print("parte 3, sucesion A con 300 vectores casi iguales al azar, sin cadena:", vacias)
    for nombre, lista in (("A", A), ("B", C)):
        palabra = {9 - i: leer(t) for i, t in enumerate(lista)}
        pares = [(b, c) for c, t in palabra.items() for b in t if len(b) == 2]
        malas = [(b, c) for b, c in pares if b[1] in palabra and (b[0],) not in palabra[b[1]]]
        repetidas = sorted({b for b, _ in pares if sum(q == b for q, _ in pares) > 1})
        print("parte 4, sucesion", nombre, "violaciones ((x, y), c):", malas, "repetidas:", repetidas)
        assert any(b[1] == c - 1 for b, c in malas)
    # Parte 5: sin W_9 hay cadena, completando hasta W_1 con palabras sin parejas.
    sueltas = [" ".join(str(x) for x in range(n)) for n in range(5, 0, -1)]
    ra = recorrer(A[1:] + sueltas, prefijos, paso_dominancia, lambda n: n)
    rb = recorrer(C[1:] + sueltas[2:], lambda o: cortes(o, w), paso_pesos, lambda n: w[n])
    print("parte 5, sin W_9, completadas hasta W_1, alcanzables en W_1:", ra[-1], rb[-1])
    assert ra[-1][0] > 0 and rb[-1][0] > 0
    print("Sin fallas.")


if __name__ == "__main__":
    main()
