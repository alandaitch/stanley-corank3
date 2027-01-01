"""Sección final de DANX1. Control independiente con Python 3.10 o posterior y -B."""
from collections import Counter
from itertools import accumulate
from random import Random

rng = Random(286340)
datos = Counter()


def cortes(L):
    return list(accumulate(L, initial=0))


def alta(V):
    # Empezar con el máximo y restar un déficit siempre que quepa.
    n, S = len(V), sum(V)
    W = sorted(V)
    A = [W.pop()]
    d = n*A[0]-S
    while W:
        v = W.pop(0 if d+n*W[0] >= S else -1)
        A.append(v)
        d += n*v-S
        assert 0 <= d <= n*(max(V)-min(V))
    assert d == 0
    return A


def congruentes(W):
    n = len(W)
    assert n % 4 == 0
    X = rng.sample(range(n), n)
    usados = set()
    for h in rng.sample(range(n-1), 3):
        P = [(X[h], X[-1])]
        for j in range(1, n//2):
            P.append((X[(h-j) % (n-1)], X[(h+j) % (n-1)]))
        A = {tuple(sorted(p)) for p in P}
        assert not A & usados
        usados |= A
        assert sorted(x for p in A for x in p) == list(range(n))
        yield [W[x]+W[y] for x, y in P]


def entrelazar(listas):
    A = []
    for V in reversed(listas):
        j = len(V)//2
        A = V[:j]+A+V[j:]
    return A


def escaleras(U):
    N = sum(U)
    return [(t, N-t) for t in cortes(U)[1:-1]]


def alturas(S, M):
    # Altura real tomando el máximo de los rectángulos en cada columna.
    H = [0]*M
    for x, y in S:
        for u in range(x):
            H[u] = max(H[u], y)
    return H


def capa(n, amplitud, menor):
    W = [rng.randint(menor, menor+amplitud) for _ in range(n)]
    W[0], W[-1] = menor, menor+amplitud
    return W


def ultima(E, b, a):
    S = [[list(reversed(alta(X))), alta(Y), list(reversed(alta(Z)))]
         for X, Y, Z in map(congruentes, E)]
    I, F, G = [[c[j] for c in S] for j in range(3)]
    X, Y, Z = map(entrelazar, (I, F, G))
    anterior = cortes(X)
    segunda = cortes(Y+[a])
    assert all(any(t <= u <= t+a for u in segunda) for t in anterior)
    p, q = min(G[0]), max(G[0])
    D = [max(W)-min(W) for W in E]
    assert min(E[0]) >= 4*sum(D[1:])
    assert a >= 4*sum(D) and b >= 4*sum(D)
    L = sum(Y)
    assert sum(Z) == L
    if b == q:
        datos['b=q'] += 1
    if p == 4*D[0]:
        datos['p=4D1'] += 1
    if b < q:
        datos['herencia'] += 1
        assert Z[-1] == q
        V = [(b+x, L+a-x) for x in cortes(Z)[:-1]]+[(L, a)]
    elif p > 4*D[0]:
        datos['rotacion'] += 1
        V = escaleras([Z[-1]]+Z[:-1]+[a+b])
    else:
        datos['subconjunto'] += 1
        H = sum(F[0][:len(F[0])//2])
        meta = H+4*sum(D[1:])
        # Programación dinámica por masa con un representante por valor.
        tabla = {0: set()}
        for j, v in enumerate(G[0]):
            tabla.update({x+v: A | {j} for x, A in tabla.items()})
        h = min(x for x in tabla if x >= meta)
        assert h-H <= b
        P = tabla[h]
        U = [v for j, v in enumerate(G[0]) if j in P]
        T = [v for j, v in enumerate(G[0]) if j not in P]
        V = escaleras(U+entrelazar(G[1:])+T+[a+b])
    M = L+a+b
    B = escaleras(Y+[a])
    for x, y in B:
        assert any(x <= u and y <= v for u, v in V)
    H = alturas(V, M)
    K = alturas(B, M)
    assert all(y <= x for x, y in zip(H, K))
    # Comparar todas las alturas por grados con una escalera ordinaria.
    # El factor 1-t permite un único aporte en el inicio y otro al final de cada columna.
    perfil = Counter(j+x for j, x in enumerate(H))
    uniforme = alturas(escaleras([a+b]+Z), M)
    assert perfil == Counter(j+x for j, x in enumerate(uniforme))
    # Los maximales de las dos losas de grosores b y c se leen en los descensos.
    c = rng.randrange(1, 17)
    esquinas = 0
    for j in range(M-1):
        if H[j] > H[j+1] and H[j] > K[j]:
            assert j+(H[j]-1)+(c-1) == M+c-3
            esquinas += 1
        if K[j] > K[j+1]:
            assert j+(K[j]-1)+(b+c-1) == M+c-3
            esquinas += 1
    assert esquinas == 2*len(Y)
    datos['maximales'] += esquinas
    datos['columnas'] += M
    datos['casos'] += 1


if __name__ == '__main__':
    for d in (1, 2, 3):
        for s in (1, 2, 3):
            for j in range(10):
                pendientes = []
                R = 0
                for i in range(d-1, 0, -1):
                    D = rng.randint(0, 3)
                    pendientes.insert(0, capa((4*s)*(2**i), D, 4*R+rng.randint(1, 5)))
                    R += D
                l = max(4*R, 2)
                for D in (0, 1, l//2, l, l+2):
                    E = [capa(4*s, D, l)]+pendientes
                    w = max(1, 4*(R+D))
                    for b in sorted({w, max(w, 2*l+D), max(w, 2*l+2*D), w+2*l+2*D}):
                        ultima(E, b, w+j)
    print(dict(datos))
