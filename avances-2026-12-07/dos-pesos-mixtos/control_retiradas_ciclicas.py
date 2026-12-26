"""Compruebe los cambios de perfil y la separación con núcleo fijo."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import comb


EJES = (0, 1, 2)
PARES = tuple(combinations(EJES, 2))
OTROS = tuple(tuple(j for j in EJES if i != j) for i in EJES)


def indice(i, j):
    return PARES.index(tuple(sorted((i, j))))


def caja(v):
    return set(product(*(range(b) for b in v)))


def soporte(pesos, largas):
    """Use subconjuntos de puntos con soporte generador."""
    n = sum(pesos)
    H = Counter()
    for k in range(3, len(pesos) + 1):
        for S in combinations(range(len(pesos)), k):
            if any(set(S) <= set(L) for L in largas):
                continue
            for v in product(*(range(pesos[i]) for i in S)):
                grado = n - sum(pesos[i] for i in S) + sum(v)
                for j in range(k - 2):
                    H[grado + j] += (-1)**j * comb(k - 3, j)
    return +H


def comprobar(G, H, n):
    assert Counter(map(sum, G)) == H
    for v in G:
        sube = False
        for i in EJES:
            u = list(v)
            u[i] += 1
            sube |= tuple(u) in G
            if v[i]:
                u[i] -= 2
                assert tuple(u) in G
        assert sube == (sum(v) < n - 3)


def intervalos(lista):
    return tuple(sorted(x for b in lista for x in range(b)))


def juntar(P, bordes, a):
    total = Counter()
    for i in EJES:
        total.update(t + j for t in P[i] for j in range(a[i]))
    for (i, j), h in zip(PARES, bordes):
        total.update(h + x + y for x in range(a[i]) for y in range(a[j]))
    return total


def retiros(entrada, pesos):
    for orden in permutations(range(len(pesos))):
        def paso(lista, h, pos):
            if pos == len(orden):
                yield tuple(sorted(lista)), tuple(h)
                return
            i = orden[pos]
            for m in sorted(set(lista)):
                if m < pesos[i]:
                    continue
                b = m - pesos[i]
                otra = list(lista)
                otra.remove(m)
                if b:
                    otra.append(b)
                sig = h[:]
                sig[i] = b
                yield from paso(otra, sig, pos + 1)
        yield from paso(entrada, [None] * len(pesos), 0)


@cache
def particiones(n, bajo=1):
    if not n:
        return ((),)
    return tuple((a,) + R for a in range(bajo, n + 1)
                 for R in particiones(n - a, a))


def locales():
    total = exitos = 0
    for W in range(2, 8):
        for k in range(3):
            for pesos in product((1, 2, 3), repeat=k):
                posibles = {intervalos(m): m for m in particiones(W + sum(pesos))}
                obtenidos = {m: set() for m in posibles.values()}
                for M in particiones(W):
                    for H in product(range(W), repeat=k):
                        total += 1
                        extras = [h + t for h, a in zip(H, pesos) for t in range(a)]
                        Z = tuple(sorted(list(intervalos(M)) + extras))
                        if Z in posibles:
                            obtenidos[posibles[Z]].add((M, H))
                            exitos += 1
                for A, sol in obtenidos.items():
                    directo = {(M, H) for M, H in retiros(A, pesos) if max(H, default=0) < W}
                    assert sol == directo
    print('Listas finales con bordes', total, 'balances locales', exitos)


def unir(I, paredes, bordes, W, a):
    G = set()
    for S in product((0, 1), repeat=3):
        libres = tuple(i for i in EJES if S[i])
        bajos = tuple(i for i in EJES if not S[i])
        if len(libres) == 3:
            pieza = I
        elif len(libres) == 2:
            pieza = paredes[bajos[0]]
        elif len(libres) == 1:
            pieza = [(x,) for x in range(W - bordes[indice(*bajos)])]
        else:
            pieza = [()]
        for p in pieza:
            v = [0] * 3
            for i, x in zip(libres, p):
                v[i] = a[i] + x
            for z in product(*(range(a[i]) for i in bajos)):
                for i, x in zip(bajos, z):
                    v[i] = x
                G.add(tuple(v))
    return G


def defectos(A, W):
    alturas = Counter(x for x, y in A)
    return tuple(sorted(W - 1 - l - alturas[l] for l in range(W)))


def todas(a):
    """Fije tres exteriores unitarios y tres emparejamientos distintos."""
    W = 3
    H = soporte(a + (1, 1, 1), ((0, 3, 4), (1, 4, 5), (2, 3, 5)))
    esperado = juntar((intervalos((1, 2)),) * 3, (0, 0, 0), a)
    opciones = [[(0, 0)] + list(c) for k in range(3)
                for c in combinations(((1, 0), (0, 1)), k)]
    exitos = impuros = total = 0
    for A in product(opciones, repeat=3):
        P = [defectos(E, W) for E in A]
        C = {(i, j): W - 1 - max(u[OTROS[i].index(3 - i - j)] for u in A[i])
             for i, j in permutations(EJES, 2)}
        for h in product(*((0, min(C[i, j], C[j, i])) for i, j in PARES)):
            total += 1
            G = unir({(0, 0, 0)}, A, h, W, a)
            coincide = Counter(map(sum, G)) == H
            assert coincide == (juntar(P, h, a) == esperado)
            if coincide:
                comprobar(G, H, W + sum(a))
                exitos += 1
                impuros += any(len(E) == 1 for E in A)
    print('Pesos', a, 'pegados', total, 'correctos', exitos, 'con inferior', impuros)


@cache
def escaleras(M):
    return tuple(sorted(set(permutations(M))))


@cache
def pared(orden):
    A = set()
    W = sum(orden)
    for j in range(1, len(orden)):
        b = sum(orden[:j])
        A.update(caja((b, W - b)))
    return A


def separacion():
    a = (3, 1, 2)
    Q = (1, 2, 3, 4)
    W = sum(Q)
    largas = ((0, 2, 3, 4), (0, 5, 6), (1, 2, 6), (1, 4, 5))
    H = soporte(a + Q, largas)
    T = ((1, 8, 1), (2, 6, 2), (3, 3, 4))
    I = set().union(*(caja(v) for v in T))
    comprobar(I, soporte(Q, ()), W)
    ejemplo = ((6, 3, 1), (6, 1, 3), (1, 3, 6))
    G = unir(I, tuple(map(pared, ejemplo)), (6, 1, 3), W, a)
    comprobar(G, H, W + sum(a))
    print('Núcleo', sorted(Counter(map(sum, I)).items()))
    print('Ejemplo', sorted(H.items()))
    g = (0, 3, 4)
    inicial = ((3, 7), (1, 4, 5), (3, 3, 4))
    esperado = juntar(tuple(map(intervalos, inicial)), g, a)
    for bits in product((0, 1), repeat=3):
        orientacion = [par if not b else par[::-1] for par, b in zip(PARES, bits)]
        salida = [[j for k, j in orientacion if k == i] for i in EJES]
        opciones = []
        for i in EJES:
            M = list(inicial[i])
            for j in salida[i]:
                m = g[indice(i, j)]
                if m:
                    M.remove(m)
                M.append(m + a[j])
            opciones.append(sorted(set(retiros(M, tuple(a[j] for j in salida[i])))))
        cuenta = [0, 0, 0, 0]
        for lista in product(*opciones):
            cuenta[0] += 1
            h = [0] * 3
            for i, (_, masas) in enumerate(lista):
                for j, masa in zip(salida[i], masas):
                    h[indice(i, j)] = masa
            assert juntar([intervalos(M) for M, _ in lista], h, a) == esperado
            for P in product(*(escaleras(M) for M, _ in lista)):
                cuenta[1] += 1
                C = {(i, j): P[i][0 if j == OTROS[i][0] else -1]
                     for i, j in permutations(EJES, 2)}
                if any(m and min(C[i, j], C[j, i]) != m for (i, j), m in zip(PARES, h)):
                    continue
                cuenta[2] += 1
                A = tuple(map(pared, P))
                for p in permutations(EJES):
                    if any((v[p[j]] - 1, v[p[k]] - 1) not in A[i]
                           for v in T for i, (j, k) in enumerate(OTROS)):
                        continue
                    cuenta[3] += 1
                    J = {tuple(v[i] for i in p) for v in I}
                    comprobar(unir(J, A, h, W, a), H, W + sum(a))
        assert cuenta[3] == (2 if bits == (0, 1, 0) else 0)
        print('Orientación', ''.join(map(str, bits)), 'cuentas', *cuenta)


if __name__ == '__main__':
    locales()
    for a in ((1, 1, 1), (1, 2, 3), (2, 4, 6), (4, 8, 16)):
        todas(a)
    separacion()
