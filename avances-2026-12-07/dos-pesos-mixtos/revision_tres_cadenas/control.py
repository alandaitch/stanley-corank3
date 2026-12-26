"""Compare los criterios contra divisibilidad directa en todas las palabras."""
from collections import Counter
from functools import cache
from itertools import product, combinations
from math import factorial


def paso(v, i, k):
    return tuple(a + k * (i == j) for j, a in enumerate(v))


def divide(v, b):
    return all(x <= y for x, y in zip(v, b))


def palabras(c, L):
    rangos = [[0] * (L + 1) for _ in range(c)]
    def avanzar(n, ejes):
        if not ejes:
            yield rangos
        for pos, (i, a) in enumerate(ejes):
            rangos[i][a] = n
            resto = ejes[:pos] + ([(i, a - 1)] if a else []) + ejes[pos + 1:]
            yield from avanzar(n + 1, resto)
    yield from avanzar(0, [(i, L) for i in range(c)])


def ganador(v, rangos):
    return min(range(len(v)), key=lambda i: rangos[i][v[i]])


def centros(c, L, tope):
    caja = list(product(range(L + 1), repeat=c))
    posibles = set()
    for orden in palabras(c, L):
        Y = 0
        for j, v in enumerate(caja):
            if all(not a or ganador(paso(v, i, -1), orden) != i
                   for i, a in enumerate(v)):
                Y |= 1 << j
        posibles.add(Y)
    bloqueos = set()
    for grupo in combinations(range(len(caja)), c):
        duenos = set()
        for i in range(c):
            alto = max(caja[j][i] for j in grupo)
            gana = [j for j in grupo if caja[j][i] == alto]
            if len(gana) == 1:
                duenos.add(gana[0])
        if len(duenos) == c:
            bloqueos.add(sum(1 << j for j in grupo))
    aceptan = revisados = 0
    for n in range(tope + 1):
        for A in combinations(range(len(caja)), n):
            m = sum(1 << j for j in A)
            directo = any(m & s == m for s in posibles)
            assert directo == all(m & u != u for u in bloqueos)
            aceptan += directo
            revisados += 1
    print('Centros', c, L, tope, revisados, aceptan)


@cache
def capa(j):
    return tuple((x, y, j - x - y) for x in range(j + 1)
                 for y in range(j + 1 - x))


def casos(d):
    D = d + 3
    posibles = sum((capa(j) for j in range(1, d + 2)), ())
    for k in range(D // 2 + 1):
        for A in combinations(posibles, k):
            if sum(D - sum(v) for v in A) > D:
                continue
            if any(sum(map(max, p, q)) < d + 2 for p, q in combinations(A, 2)):
                continue
            resto = [t for t in capa(d) if not any(divide(v, t) for v in A)]
            for m in range(1, len(resto) + 1):
                for T in combinations(resto, m):
                    yield A, T


def sombra(V, L):
    for j in reversed(range(L)):
        for t in capa(j):
            x, y, z = (V[paso(t, i, 1)] for i in range(3))
            V[t] = x | y | z
    return V


def evaluar(d):
    L = d + 1
    datos = list(casos(d))
    total = (1 << len(datos)) - 1
    puntos = sum((capa(j) for j in range(L + 1)), ())
    F, C, A = {}, {}, {}
    for t in puntos:
        mascara = lambda cond: sum(1 << k for k, (a, s) in enumerate(datos)
                                   if cond(a, s))
        A[t] = mascara(lambda a, s: t in a)
        C[t] = mascara(lambda a, s: any(divide(v, t) for v in a))
        F[t] = mascara(lambda a, s: not any(divide(t, v) for v in s))
        assert not (C[t] & ~F[t])

    def directo(orden):
        desplazar = {t: paso(t, ganador(t, orden), 1) for t in puntos}
        J = {t: total ^ C[t] for t in puntos}
        uno = total
        for t in puntos:
            if sum(t) < L:
                u = desplazar[t]
                uno &= ~A[u]
                J[u] &= ~F[t]
        I = sombra({t: J[t] for t in capa(L)}, L)
        for t in puntos:
            uno &= ~(I[t] ^ J[t])
        dos = uno
        U = dict.fromkeys(capa(L + 1), 0)
        for t in capa(L):
            U[desplazar[t]] |= J[t]
        M = sombra(U, L + 1)
        for t in puntos:
            dos &= ~(J[t] & ~M[desplazar[t]])
        return uno, dos

    previo = Counter(map(directo, palabras(3, L)))
    assert previo.total() == factorial(3 * L + 3) // factorial(L + 1)**3

    @cache
    def cara(b, i):
        return [v for v in puntos if v[i] == b[i] and divide(v, b)]

    def transicion(b, previas, i):
        uno = total
        for v in cara(b, i):
            if sum(v) <= d:
                uno &= ~A[paso(v, i, 1)]
            if sum(v) >= d:
                continue
            for j in range(3):
                if i != j and v[j] == b[j]:
                    z = paso(paso(v, i, 1), j, 1)
                    uno &= ~(F[v] & ~C[v] & ~C[z])
        dos = uno
        anteriores = [previas[i]] if previas[i] is not None else []
        if b[i] == 0:
            anteriores.append(b)
        for p in anteriores:
            def presente(v):
                z = paso(v, i, -1)
                if v[i] and divide(z, b):
                    return total & ~C[v] & ~F[z]
                return total & ~C[v]
            for v in cara(p, i):
                if sum(v) >= L:
                    continue
                pedir = presente(v) & F[v]
                mismo = otro = 0
                for j in range(3):
                    if i != j:
                        z = paso(v, j, 1)
                        if v[j] == p[j]:
                            otro |= total & ~C[z]
                        else:
                            mismo |= presente(z)
                uno &= ~(pedir & ~(mismo | otro))
                dos &= ~(pedir & ~mismo)
        return uno, dos

    @cache
    def avanzar(b, previas):
        if max(b) < 0:
            return Counter({(total, total): 1})
        respuestas = Counter()
        for i in range(3):
            if b[i] < 0:
                continue
            u, v = transicion(b, previas, i)
            p = previas[:i] + (b,) + previas[i + 1:]
            for (x, y), cantidad in avanzar(paso(b, i, -1), p).items():
                respuestas[u & x, v & y] += cantidad
        return respuestas

    dinamico = avanzar((L, L, L), (None, None, None))
    assert dinamico == previo
    unitarios = repetibles = 0
    for uno, dos in previo:
        unitarios |= uno
        repetibles |= dos
    print('Grado', d, 'datos', len(datos), 'palabras', previo.total(),
          'estados', avanzar.cache_info().currsize, 'primero', unitarios.bit_count(),
          'ambos', repetibles.bit_count())


if __name__ == '__main__':
    for tupla in ((2, 2, 9), (3, 1, 8), (3, 2, 4), (4, 1, 16)):
        centros(*tupla)
    for d in range(3):
        evaluar(d)
