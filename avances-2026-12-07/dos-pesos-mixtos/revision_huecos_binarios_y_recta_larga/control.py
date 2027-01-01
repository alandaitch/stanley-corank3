"""Control independiente del criterio por huecos y del caso de una recta larga."""
from collections import Counter
from itertools import accumulate, product
from math import comb


def es_estado(V):
    return V[0] == 0 and all(b-a in (0, 1) for a, b in zip(V, V[1:]))


def sumar(A, B):
    return tuple(x+y for x, y in zip(A, B))


def restar(A, B):
    return tuple(x-y for x, y in zip(A, B))


def sucesion(Y, final=False):
    n = len(Y[0])
    alto = n-int(final)
    assert all(es_estado(L[:alto]) for L in Y)
    B = tuple(range(alto))
    pasos = []
    for g in reversed(Y):
        d = restar(B, g)
        # Cálculo explícito del mínimo de cada sufijo.
        A = tuple(accumulate(d[::-1], min))[::-1]
        Q = sumar(A, g)
        assert es_estado(A) and es_estado(Q)
        pasos.append((A, Q, g))
        B = A
    V = (0,)*n
    libres = []
    for A, Q, g in reversed(pasos):
        while V[:alto] != A:
            X = tuple(int(x < y) for x, y in zip(V, A))
            if final:
                X += X[-1:]
            libres.append((V, X))
            V = sumar(V, X)
            assert es_estado(V)
        V = sumar(V, g)
        assert V[:alto] == Q and es_estado(V)
    assert V == tuple(range(n))
    assert len(libres) <= alto-1-Y[-1][alto-1]
    return libres


def dividir(U, X):
    V = sumar(U, X)
    while U != V:
        for i, (x, y) in enumerate(zip(U, V)):
            if x == y:
                continue
            if (i == 0 or x == U[i-1]+1 or
                    (i+1 < len(U) and x == U[i+1])):
                continue
            U = U[:i]+(x+1,)+U[i+1:]
            assert es_estado(U)
            break
        else:
            raise AssertionError('No se pudo partir')


def pequenas():
    ok = ex = 0
    for n, s in ((4, 4), (5, 3)):
        estados = [tuple(accumulate(p, initial=0)) for p in product((0, 1), repeat=n-1)]
        for Y in product(estados, repeat=s):
            if any(sum(fila) > r for r, fila in enumerate(zip(*Y))):
                continue
            cols = sucesion(Y)
            ok += 1
            for V, X in cols:
                dividir(V, X)
                ex += sum(X)
    print('Listas de estados', ok, 'particiones binarias por paso', ex)


def columna(n, alturas):
    partes = sorted(j for h in alturas for j in range(1, h+1))
    assert len(partes) < n
    return tuple([0]*(n-len(partes))+partes)



def triangulos():
    # Las tres listas se construyen a partir de tres rectas con intersecciones distintas.
    casos = Counter()
    for a in range(1, 9):
        for b in range(a, 10):
            for c in range(b, 12):
                n = a+b+c
                grupos = []
                for h in (a, b, c):
                    grupos.append((h, set(range(sum(x-1 for x, _ in grupos),
                                                sum(x-1 for x, _ in grupos)+h-1))))
                # Parejas entre los interiores de los otros dos lados.
                C = []
                for i, (h, _) in enumerate(grupos):
                    p = min(len(grupos[j][1]) for j in range(3) if j != i)
                    C.append([h]+[1]*p)
                if b == 1:
                    # La mayor queda al final, las demás y parejas libres ocupan filas distintas.
                    cols = []
                    u = n
                    for ancho in [len(C[0]), len(C[1])] + [1]*(n-1-len(C[0])-len(C[1])):
                        cols.append(tuple(int(u-ancho <= r < u) for r in range(n)))
                        u -= ancho
                    cols.append(columna(n, C[2]))
                    V = (0,)*n
                    for X in cols:
                        V = sumar(V, X)
                        assert es_estado(V)
                    assert u == 1 and V == tuple(range(n))
                    casos['intervalos'] += 1
                elif a == 1:
                    A = list(columna(n, C[0]))
                    A.append(A.pop(0))
                    sucesion([columna(n, C[1]), tuple(A), columna(n, C[2])], final=True)
                    casos['bajada'] += 1
                else:
                    for k in range(3):
                        i, j = (k+1) % 3, (k+2) % 3
                        M = columna(n, [C[i][0], C[j][0]])
                        E = columna(n, C[i][1:]+C[j][1:])
                        sucesion([M, E, columna(n, C[k])])
                        casos['unión'] += 1
    print('Tres listas', sorted(casos.items()))


def largo(t, m, color, rectas, extra=0):
    # Rectas, salvo la principal y las parejas, agrupadas por color.
    n = 13*t
    K = n-t
    F = comb(n, 2)-comb(K, 2)-sum(comb(h+1, 2) for L in rectas for h in L)
    assert 0 <= extra <= F and sum(rectas[1])+extra <= m*t
    if m <= 4:
        rectas = [rectas[0], rectas[1]+[1]*extra]
        F -= extra
        extra = 0
    X = sorted(rectas[color], reverse=True)
    Y = sorted(rectas[1-color], reverse=True)
    d = X.pop(0) if X else 0
    a, b = max(X, default=0), max(Y, default=0)
    u = t-a-b
    assert u >= -1
    if u < 0:
        B = columna(n, Y)
        A = list(columna(n, X+[d]))
        A.append(A.pop(A.index(a-1)))
        Z = columna(n, [K-1])
        columnas = [B, tuple(A), Z]
        positivas = 1+color
    else:
        columnas = []
        positivas = color
        for g, L in ((color, X), (1-color, Y)):
            corte = 0
            for j in range(len(L)):
                if sum(L[corte:j+1]) > n-2*t:
                    columnas.append(columna(n, L[corte:j]))
                    positivas += g
                    corte = j
            if corte < len(L):
                columnas.append(columna(n, L[corte:]))
                positivas += g
        columnas.append(columna(n, [K-1]+([d] if d else [])))
    for r, fila in enumerate(zip(*columnas)):
        assert sum(fila) <= r
    libres = sucesion(columnas, final=u < 0)
    assert sum(sum(X) for U, X in libres) == F
    libres.sort(key=lambda f: -sum(f[1]))
    assert positivas <= m and sum(sum(X) for U, X in libres[:m-positivas]) >= extra
    return u, len(columnas), len(libres)


def familias():
    negativos = positivos = maximo = binarias = 0
    for m in (2, 3, 4):
        # Z marcada, una terna no marcada, dos parejas de otro centro.
        u, _, _ = largo(2, m, 1, [[2], []], 2)
        assert u == -1
        negativos += 1
    for t in range(3, 17):
        for m in (2, 4, 5, 12):
            # Tres secantes con distintos puntos sobre Z.
            # B cubre t-1 puntos. A y D usan el otro y dos puntos de B.
            u, _, _ = largo(t, m, 0, [[2, 2], [t-1]])
            assert u == -1
            negativos += 1
    for t in (3, 5, 9, 17, 35, 45, 59):
        for m in (2, 4, 5, 17, 31):
            # Cada pareja exterior a Z se une a Z con índice i+j.
            for g in (0, 1):
                u, p, k = largo(t, m, g, [[2]*comb(t, 2), []])
                assert u >= 0
                positivos += 1
                maximo = max(maximo, p)
                binarias = max(binarias, k)
            # Todas las secantes son parejas. Se marcan las de m emparejamientos.
            u, p, k = largo(t, m, 0, [[], []], min(m, nmax(t))*t)
            positivos += 1
            maximo = max(maximo, p)
            binarias = max(binarias, k)
    print('Recta larga. u negativo', negativos, 'restantes', positivos,
          'máximo de especiales', maximo, 'máximo de binarias', binarias)


def nmax(t):
    return 12*t


if __name__ == '__main__':
    pequenas()
    triangulos()
    familias()
