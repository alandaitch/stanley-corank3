"""Ejemplos de FANO_AISLADOS.md. Ningún humano revisó este archivo.

Uso: python3 -B control_fano_aislados.py
Comprueba ejemplos, sin inferir de ellos la prueba ni su complejidad.
"""
from itertools import accumulate, permutations, product
from functools import lru_cache
from random import Random
from collections import Counter


FILAS = [
    ("013 024 056 125 146 236 345", 0, 1, 2),
    ("014 023 056 125 136 246 345", 0, 2, 1),
    ("014 025 036 123 156 246 345", 1, 2, 0),
]


def prediccion(a, u, il, ix, id_):
    l, x, d, r, s, g = a[il], a[ix], a[id_], *a[3:]
    q = max(l+g, x+s, d+r)
    if q+sum(u) >= r+s:
        return 1
    if q >= l+x+d:
        return 2
    if x == l:
        return 3
    if d+sum(u) >= r:
        return 4
    if any(x-l <= sum(e*v for e, v in zip(signos, u)) <= x+d-r
           for signos in product((-1, 0, 1), repeat=len(u))):
        return 5
    return 0


def busca(a, u, texto, completa):
    k = len(u)
    pesos = u+a
    ternas = [tuple(k+int(c) for c in t) for t in texto.split()]
    if not completa:
        ternas = [t for t in ternas if t[2] != k+3]
    # Descendemos desde el final. La primera palabra sin parejas
    # acepta toda disposición por tener saltos de tamaño <= ventana.
    @lru_cache(None)
    def ordenes(i):
        parejas = [(x, y) for x, y, j in ternas if j == i]
        usados = {v for p in parejas for v in p}
        masas = [pesos[x]+pesos[y] for x, y in parejas]
        masas += [pesos[x] for x in range(i) if x not in usados]
        return tuple(tuple(accumulate(p))[:-1] for p in sorted(set(permutations(masas))))

    @lru_cache(None)
    def prueba(i, nuevo):
        for viejo in ordenes(i):
            if nuevo is not None and not all(any(c <= t <= c+pesos[i] for t in nuevo)
                                             for c in viejo):
                continue
            if all(j != i for x, y, j in ternas) or prueba(i-1, viejo):
                return True
        return False

    return prueba(k+6, None)


def main():
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    print("Fano con aislados. Ningún humano revisó este archivo.")
    rng = Random(19122026)
    cuenta = Counter()
    for fila, (texto, l, x, d) in enumerate(FILAS):
        for completa in (False, True):
            for k in range(3):
                pruebas = []
                for _ in range(20):
                    a = sorted(rng.randint(10, 22) for _ in range(6))
                    u = sorted(rng.randint(1, 3) for _ in range(k))
                    pruebas.append((a, u))
                if k == 2:
                    pruebas += [([20, 21, 24, 39, 40, 41], u) for u in ([1, 8], [2, 7])]
                for a, u in pruebas:
                    opcion = prediccion(a, u, l, x, d)
                    resultado = busca(a, u, texto, completa)
                    assert resultado == bool(opcion), (fila, completa, a, u)
                    cuenta[opcion] += 1
                    if a == [20, 21, 24, 39, 40, 41] and fila == 1 and completa:
                        print("Segunda fila. Aislados", u, "Pila:", resultado)
    print(sum(cuenta.values()), "casos. Primera condición satisfecha (0 si no hay pila):",
          sorted(cuenta.items()))
    assert set(cuenta) == set(range(6))
    print("RESULTADO: todas las comparaciones coinciden.")


if __name__ == "__main__":
    main()
