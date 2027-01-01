"""Comprobación independiente para PPCX1, PPCX2 y PPCX3. Python 3.10 con -B."""
from itertools import combinations, accumulate
from collections import Counter, defaultdict
from random import Random

total = Counter()
rng = Random(710020)


def cajas(w, exteriores=False, tramos=()):
    s = list(accumulate(w, initial=0))
    n = sum(w)
    V = set()
    for i, j in combinations(range(1, len(w)), 2):
        if any(a < i and j < b for a, b in tramos):
            continue
        u = s[i], n-s[j], s[j]-s[i]
        V.add((u[2], u[1], u[0]) if exteriores else u)
    return V


def control(w, largas, V):
    n = sum(w)
    pares = set(combinations(range(len(w)), 2))
    for L in largas:
        for ij in combinations(sorted(L), 2):
            pares.remove(ij)
    lineas = list(largas)+list(pares)
    T = 1-len(w)+sum(len(L)-1 for L in lineas)
    assert len(V) == T and all(min(v) > 0 and sum(v) == n for v in V)
    cortes = list(accumulate(w))
    assert all(any(x <= t <= n-y for t in cortes) for x, y, _ in V)
    objetivo = Counter({0: 1, n: -T})
    for a in w:
        objetivo[n-a] -= 1
    for L in lineas:
        objetivo[n-sum(w[i] for i in L)] -= 1
        for i in L:
            objetivo[n-w[i]] += 1
    h = [0]*(n+1)
    entrada = defaultdict(list)
    for x, y, z in V:
        entrada[x].append((z, y))
    columna = [0]*(n+1)
    for x in range(n-2, 0, -1):
        for z, y in entrada[x]:
            columna[z] = max(columna[z], y)
        altura = 0
        for z in range(n-x-1, 0, -1):
            altura = max(altura, columna[z])
            h[x+z-2] += 1
            h[x+z-2+altura] -= 1
    serie = list(accumulate(h))
    for _ in range(3):
        serie = [a-b for a, b in zip(serie, [0]+serie)]
    assert serie == [objetivo[i] for i in range(n+1)]
    total['maximales'] += T
    total['series'] += 1


def paso(T, Q, reales, virtuales):
    U, S, V = T
    W, E, H = Q
    A, D, r = sum(U), sum(W), len(U)
    R = [(i, r+a, r+b) for i, fila in enumerate(reales) for a, b in fila]
    L = S+[tuple(r+j for j in f) for f in E]+R
    clases = lambda M: Counter((U[i], *sorted([W[a], W[b]]))
                                for i, F in enumerate(M) for a, b in F)
    assert clases(reales) == clases(virtuales)
    if clases(reales) and reales != virtuales:
        total['con parejas virtuales distintas'] += 1
    puntos = {(x, y, z+D) for x, y, z in V} | {(x+A, y, z) for x, y, z in H}
    x = 0
    previo = []
    for i, a in enumerate(U):
        x += a
        omitidos = {j for j, k in virtuales[i] if k == j+1}
        assert len(omitidos) == len(virtuales[i])
        cortes = [0]+[z for t, z in enumerate(accumulate(W)) if t not in omitidos]
        if previo:
            assert all(any(t <= s <= t+a for s in previo) for t in cortes)
        previo = cortes
        for z in cortes[1:]:
            y = A+D-x-z
            if y:
                puntos.add((x, y, z))
    assert all(any(z <= t <= D-y for t in previo) for x, y, z in H)
    control(U+W, L, puntos)
    return U+W, L, puntos


def ronda(q):
    r = q-1
    return [[(i, r)]+[((i-j)%r, (i+j)%r) for j in range(1, q//2)] for i in range(r)]


def fano(w):
    triples = [(a-1, b-1, c-1) for a, b, c in combinations(range(1, 8), 3) if a ^ b == c]
    E = [(x, y, 7-x-y) for x in range(1, 6) for y in range(1, 7-x)]
    for G in combinations(E, 8):
        pre = {tuple(a-(j == i) for i, a in enumerate(v))
               for v in G for j in range(3) if v[j] >= 2}
        if len(pre) == 10:
            return [w]*7, triples, {tuple(w*a for a in v) for v in G}
    raise AssertionError


def pruebas():
    # Las filas del Fano no se usan como pareja exterior.
    for w in range(1, 6):
        U = [1, 2*w, w]
        paso((U, [], cajas(U)), fano(w), [[], [], []], [[], [], []])
    for _ in range(120):
        w = rng.randint(1, 9)
        q = rng.choice([6, 8, 10])
        r = rng.randrange(2, q)
        U = [rng.randint(1, 8) for _ in range(r)]
        U[0] = U[1]
        h = [rng.randint(0, q//2)]
        for a in U[1:]:
            h.append(rng.randint(h[-1] if a < w else 0, q//2))
        W = [w]*q
        real = [F[:i] for i, F in zip(h, ronda(q))]
        real[0], real[1] = real[1], real[0]
        virtual = [[(2*t, 2*t+1) for t in range(k)] for k in h]
        paso((U, [], cajas(U)), (W, [], cajas(W, True)), real, virtual)
    for _ in range(120):
        u, v, p, q = sorted(rng.sample(range(1, 13), 4), reverse=True)
        W = [u, v]*3+[p, q]*3
        U = [rng.randint(v, v+5) for _ in range(3)]
        E = [(0, 1, 2), (6, 7, 8)]
        H = cajas(W, True, [(0, 3), (6, 9)])
        real, virtual = [], []
        for i in range(3):
            F, Z = [], []
            for s in [0, 6]:
                B = [(s+2*t, s+2*((t+i)%3)+1) for t in range(3)]
                B = [(x, y) for x, y in B if max(x, y) >= s+3 and rng.randrange(4)]
                F.extend(B)
                Z.extend((s+2*t, s+2*t+1) for t in range(len(B)))
            real.append(F)
            virtual.append(Z)
        paso((U, [], cajas(U)), (W, E, H), real, virtual)
    for _ in range(4):
        U = [rng.randint(1, 4) for _ in range(3)]
        T = U, [(0, 1, 2)], set()
        for d in range(5):
            r = len(T[0])
            v, w = sorted(rng.sample(range(1, 6), 2), reverse=True)
            W = [v]+[w]*r
            virtual = [[(t, t+1) for t in range(0, r+1, 2)] for _ in range(r)]
            T = paso(T, (W, [], cajas(W, True)), ronda(r+1), virtual)
            assert len(T[1])*3 == len(T[0])*(len(T[0])-1)//2
            total['duplicaciones'] += 1
    for k in sorted(total):
        print(k, total[k])


if __name__ == '__main__':
    pruebas()
