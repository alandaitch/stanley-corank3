"""Orden simultáneo y recortes indivisibles. Python 3.12, con aserciones."""
from itertools import product, permutations
from control_recorte_esquinas import listas, masas, verificar

assert __debug__


def bits(x):
    while x:
        b = x & -x
        yield b
        x -= b


def cuadrado(r, n):
    """Refinamientos internos y sumideros de toda la cuadrícula completada."""
    factores = [tuple(permutations(bits(z))) for _, _, p, q in r for z in (p, q)]
    subconjuntos = [tuple(bits(X)) for X in range(1, 1 << n)]
    puntos = tuple(bits((1 << n) - 1))
    cuenta = 0
    for eleccion in product(*factores):
        orden = {}
        for i, (x, y, _, _) in enumerate(r):
            for h, p in enumerate(eleccion[2*i]):
                for k, q in enumerate(eleccion[2*i+1]):
                    orden[p, q] = (x.bit_count() + h, y.bit_count() + k)
        for p in puntos:
            for q in puntos:
                if p >= q:
                    orden[p, q] = (n + p, n + (1 << n) - q)
        for A, B in product(subconjuntos, repeat=2):
            ultimos = {p: max(B, key=lambda q: orden[p, q][1]) for p in A}
            assert sum(max(A, key=lambda h: orden[h, q][0]) == p
                       for p, q in ultimos.items()) == 1
        cuenta += 1
    return cuenta


def precedencias(r):
    # Para cada pieza, todas las posteriores en cualquiera de sus palabras.
    salida = []
    for _, _, p, q in r:
        salida.append({i for i, (X, Y, P, Q) in enumerate(r)
                       if (p & P and q & Y) or (q & Q and p & X)})
    return salida


def ejecutar(r, pesos, m, salida):
    n = len(pesos)
    todo = (1 << n) - 1
    pendientes = set(range(len(r)))
    etiquetas = [m[x | p] + m[y | q] for x, y, p, q in r]
    mono = all(etiquetas[i] <= etiquetas[j] for i in pendientes for j in salida[i])
    creados = set(bits(todo))
    # Los bloques verticales son negativos. Las letras son bits.
    tramos = [z for p in bits(todo) for z in (-p, p)]
    fuera = []
    maximos = local = True
    while pendientes:
        ultimas = [i for i in pendientes if not (salida[i] & pendientes)]
        assert ultimas
        k = max(ultimas, key=lambda i: (etiquetas[i], i))
        x, y, p, q = r[k]
        assert p in creados and q in creados and (p | q) not in creados
        creados.add(p | q)
        # Buscar el vértice real y todas las etiquetas de esquinas.
        A, B, mejor = 0, todo, 0
        hallados = []
        for i, z in enumerate(tramos[:-1]):
            if z < 0:
                B ^= -z
                continue
            A |= z
            mejor = max(mejor, m[A] + m[B])
            if z & p == p and (-tramos[i+1]) & q == q:
                assert A ^ p == x and B ^ q == y
                hallados.append(i)
        i, = hallados
        u, v, X, Y = m[x | p], m[y | q], m[x], m[y]
        maximos &= u + v == mejor
        for c, d, a, b in fuera:
            if (c == u and d < v and b > Y) or (d == v and c < u and a > X):
                local &= u + v <= a + b
        fuera.append((X, Y, u, v))
        tramos[i:i+2] = [tramos[i] - p, -q, p, tramos[i+1] + q]
        fundidos = []
        for z in tramos:
            if z:
                if fundidos and z * fundidos[-1] > 0:
                    fundidos[-1] += z
                else:
                    fundidos.append(z)
        tramos = fundidos
        pendientes.remove(k)
    assert tramos == [-todo, todo]
    assert mono == maximos
    assert local == verificar(r, m, pesos)
    assert not mono or local
    return int(local), int(maximos)


def programa(n):
    total = pruebas = mono = maximas = completos = 0
    datos = [(w, masas(w)) for w in ((1,) * n, tuple(128 - 2**i for i in range(n)),
                                     tuple(3**i for i in range(n)))]
    for r in listas(n):
        total += 1
        if n <= 4:
            completos += cuadrado(r, n)
        salida = precedencias(r)
        for w, m in datos:
            pruebas += 1
            ok, pleno = ejecutar(r, w, m, salida)
            mono += ok
            maximas += pleno
    print(n, total, completos if n <= 4 else '-', pruebas, mono, maximas)


if __name__ == '__main__':
    print('Puntos, recubrimientos, refinamientos, pruebas, locales, máximas')
    for n in (3, 4, 5):
        programa(n)
