"""Verificación discreta de PALABRAS_FERRERS.md. Python 3.10 o posterior."""

from itertools import combinations, product
from collections import Counter
from functools import cache

E = (1, 2, 4, 8)
TODOS = 15


def subconjuntos(S):
    b = S
    while True:
        yield b
        if not b:
            break
        b = (b-1) & S


def bosques():
    yield list(combinations(E, 2))
    for a, b, c in combinations(E, 3):
        p = TODOS ^ a ^ b ^ c
        resto = [(i, j) for i, j in combinations(E, 2) if (i | j) & p]
        yield resto+[(a | b, c), (a, b)]
        yield resto+[(a, b | c), (b, c)]


def piezas(p, q):
    libres = TODOS ^ p ^ q
    for x in subconjuntos(libres):
        for y in subconjuntos(libres ^ x):
            u, v = x | p, y | q
            if u.bit_length() < (v & -v).bit_length():
                yield p, q, x, y


@cache
def celdas(p, q, x, y):
    # Con potencias de dos, cada máscara representa su masa.
    return sum(((1 << p)-1) << (x+15*j) for j in range(y, y+q))


def colocaciones(bosque):
    for lista in product(*(piezas(*b) for b in bosque)):
        mascaras = [celdas(*s) for s in lista]
        if sum(v.bit_count() for v in mascaras) != sum(mascaras).bit_count():
            continue
        # Las piezas están dentro del tablero y suman su área.
        yield lista


def ferrers(rs, m):
    vecinos = []
    for i in E:
        v = 0
        for j, (p, q, x, y) in enumerate(rs):
            if p & i and m >> j & 1:
                v |= q
        vecinos.append(v)
    return all((a | b) in (a, b) for a, b in combinations(vecinos, 2))


def precedencias(rs):
    return {(i, j) for i, (p, q, x, y) in enumerate(rs)
            for j, (a, b, u, v) in enumerate(rs)
            if (q & b and (p & u)) or (p & a and (q & v))}


def inicial(m, prev):
    return all(m >> i & 1 or not m >> j & 1 for i, j in prev)


def datos(rs, masas):
    cuadros = [(masas[x], masas[y], masas[p|x], masas[q|y]) for p, q, x, y in rs]
    aristas = {(i, j) for i, (x, y, u, v) in enumerate(cuadros)
               for j, (a, b, c, d) in enumerate(cuadros) if i != j and x < c and y < d}
    etiquetas = [u+v for x, y, u, v in cuadros]
    return aristas, etiquetas


def resumen():
    c = Counter()
    pesos = list(product((1, 2, 3), repeat=4))
    mat = [[sum(v for i, v in zip(E, w) if i & j) for j in range(16)] for w in pesos]
    for bosque in bosques():
        for rs in colocaciones(bosque):
            c["colocaciones"] += 1
            prev = precedencias(rs)
            conjuntos = range(1 << len(rs))
            iniciales = {m for m in conjuntos if inicial(m, prev)}
            anidados = {m for m in conjuntos if ferrers(rs, m)}
            for masas in mat:
                geom, et = datos(rs, masas)
                ideales = {m for m in conjuntos if inicial(m, geom)}
                assert iniciales == (anidados & ideales)
                c["elecciones"] += len(conjuntos)
                c["iniciales"] += len(iniciales)
                c["ideales no iniciales"] += len(ideales-iniciales)
                fisica = all(et[i] <= et[j] for i, j in geom)
                orden = all(et[i] <= et[j] for i, j in prev)
                assert not orden or fisica
                c["monótonas en tablero"] += fisica
                c["monótonas en palabras"] += orden
    for k, v in c.items():
        print(k, v)
    assert c["colocaciones"] == 107


def separacion():
    w = [1, 2, 3, 1]
    m = [sum(v for i, v in zip(E, w) if j & i) for j in range(16)]
    for primera in ((4, 8, 2), (8, 4, 2)):
        filas = (primera, (8, 4), (8,))
        rs = [(E[i], q, E[i]-1, sum(f[:k])) for i, f in enumerate(filas) for k, q in enumerate(f)]
        geom, et = datos(rs, m)
        prev = precedencias(rs)
        assert all(et[i] <= et[j] for i, j in geom)
        assert all(et[i] <= et[j] for i, j in prev) == (primera[0] == 8)
        elegidas = sum(1 << i for i, v in enumerate(et) if v <= 4)
        print("Primera columna", [q.bit_length() for q in primera],
              "etiquetas", et, "Ferrers en umbral cuatro", ferrers(rs, elegidas))


if __name__ == "__main__":
    resumen()
    separacion()
