"""Control de HCLX. Requiere asignar_tres_rayos.py, Python 3.10 o posterior, -B."""
from itertools import product, combinations, accumulate
from collections import Counter, defaultdict
from random import Random
import json
import sys

from asignar_tres_rayos import lugares, esquinas, central, verificar, I


def peso(w, A):
    return sum(w[t] for t in A)


def ordenes(C, F, E):
    # Cada recta soporte se procesa en sentido del rayo.
    R = []
    for i in I:
        L = []
        grupos = defaultdict(list)
        for p, (x, y) in enumerate(C):
            apoyo = (y, x, x-y)[i]
            h = (-x, -y, x)[i]
            grupos[apoyo].append((h, p))
        for clave in sorted(grupos):
            A = []
            for _, p in sorted(grupos[clave]):
                j = next((t for t in range(len(A)) if A[t] in E[p]), len(A))
                A[j:j] = F[p]
            L.extend(A)
        R.append({a: j for j, a in enumerate(L)})
    return R


def local(b, F, L, E, R, w):
    # Umbrales ordenados, con potencias de cuatro de valor absoluto distinto.
    segmentos = []
    marcas = [{0} for _ in I]
    h = 0
    for i in I:
        e = E.intersection(L[i])
        assert len(e) <= 1
        negativos = [s for s in L[i] if s not in e and R[i][s] < R[i][F[0]]]
        positivos = [s for s in L[i] if s not in e and R[i][s] > R[i][F[0]]]
        for s in negativos[::-1]+positivos:
            d = 4**h * (1 if s in positivos else -1)
            h += 1
            segmentos.append((i, s, d))
            marcas[i].add(d)
        for s in e:
            segmentos.append((i, s, 0))
    # Intersecciones de pares de rectas. Las tres diferencias suman cero.
    eventos = set()
    for i, j in combinations(I, 2):
        for u, v in product(marcas[i], marcas[j]):
            t = [0, 0, 0]
            t[i], t[j], t[3-i-j] = u, v, -u-v
            eventos.add(tuple(t))
    for t in sorted(eventos):
        y = (-t[1], t[0], 0)
        cara = [i for i in I if y[i] == max(y)]
        a = list(b)
        U = [[], [], []]
        for i, s, d in segmentos:
            if d == t[i]:
                U[i].append(s)
            else:
                a[(i+(1 if t[i] > d else 2))%3] += w[s]
        if len(cara) == 3:
            d = [peso(w, q) for q in U]
            yield from esquinas(a, peso(w, F)+sum(d), d)
            continue
        if len(cara) == 2:
            i = 3-sum(cara)
            U[i].extend(F)
            U[i].sort(key=R[i].get)
        else:
            a[cara[0]] += peso(w, F)
        if sum(map(bool, U)) == 2:
            yield from central(a, U, w, [])


def construir(centros, pesos, elegidos, completos=(), capas=()):
    """elegidos[p] usa índices de individuos desde cero. En completos se elige todo."""
    C = list(map(tuple, centros))
    assert len(C) == len(pesos) == len(elegidos) and all(pesos)
    w = [a for f in pesos for a in f]
    assert all(isinstance(a, int) and a > 0 for a in w)
    K = set(completos)
    W = list(map(sum, pesos))
    cortes = list(accumulate(map(len, pesos), initial=0))
    F = [list(range(r, s)) for r, s in zip(cortes, cortes[1:])]
    E = list(map(set, elegidos))
    eventos = list(lugares(C))
    vias = {p: L for p, L, _ in eventos if p is not None}
    for p in K:
        E[p] = {u for B in vias[p] for q in B for u in F[q]}
    R = ordenes(C, F, E)
    V = set()
    solicitadas = {(x, y): h for x, y, h in capas}
    adicionales = []
    rectas = {p: set(F[p]) | E[p] for p in range(len(C))}
    usadas = set()
    for p, rayos, fijos in eventos:
        b = tuple(sum(W[q] for q in f) for f in fijos)
        L = [sorted((s for q in rayos[i] for s in F[q]), key=R[i].get) for i in I]
        if p is None:
            A = []
            if all(L):
                X, Y = C[rayos[1][0]][0], C[rayos[0][0]][1]
                if (X, Y) in solicitadas:
                    h = solicitadas.pop((X, Y))
                    assert 0 < h <= min(map(len, L))
                    A = [v for v in product(range(h), repeat=3) if sum(v) == 3*(h-1)//2]
                    adicionales.extend([[L[i][v[i]] for i in I] for v in A])
            V.update(central(b, L, w, A))
            continue
        assert E[p] <= set().union(*L)
        if p not in K:
            V.update(local(b, F[p], L, E[p], R, w))
            continue
        for i, f in enumerate(L):
            if len(f) <= 1:
                continue
            q = next(q for q in rayos[i] if rectas[q] == set(f))
            assert q in K and q not in usadas
            assert all(not vias[q][j] for j in I if j != i)
            # Un cruce interior de distintas direcciones tendría exactamente
            # el mismo conjunto de centros recibidos por la dirección i.
            assert not any(r is None and A[i] == rayos[i] for r, A, _ in eventos)
            usadas.add(q)
        d = [peso(w, f) for f in L]
        V.update(esquinas(b, W[p]+sum(d), d))
    lineas = [list(L) for p, L in rectas.items() if p not in usadas and len(L) >= 2]
    assert not solicitadas
    return verificar(w, lineas+adicionales, {v for v in V if min(v) > 0})


def cuadricula(m, s, rng):
    C = list(product(range(1, m+1), repeat=2))
    E = []
    for x, y in C:
        if 1 < x < m and 1 < y < m:
            puntos = [(x+1, y), (x, y+1), (x-1, y-1)]
            E.append([s*C.index(q)+i%s for i, q in enumerate(puntos)])
        else:
            E.append([])
    W = [[rng.randint(1, 4) for _ in range(s)] for _ in C]
    z = construir(C, W, E)
    B = [L for L in z['largas'] if len(L) == s+3]
    assert len(B) == (m-2)**2
    grado = Counter(u for L in B for u in L)
    for x, y in product(range(3, m-1), repeat=2):
        assert min(grado[s*C.index((x, y))+i] for i in range(s)) >= 1+3//s
    return z


def tres_haces(m, rng):
    C = [(0, 0)]
    for r in range(1, m+1):
        C += [(r, 0), (0, r), (-r, -r)]
    K = list(range(len(C)))
    E = [[] for _ in C]
    C.extend((r, -2*m-t) for r, t in product(range(1, m+1), repeat=2))
    for x, y in C[len(K):]:
        t = -y-2*m
        A = [C.index((x, 0))]
        if x < m and t < m:
            A += [C.index(q) for q in [(x+1, y), (x-1, y-1)] if q in C]
        E.append(A)
    W = [[rng.randint(1, 6)] for _ in C]
    z = construir(C, W, E, K)
    assert K in z['largas']
    for r in range(2, m):
        assert sum(len(f) == 4 and C.index((r, 0)) in f for f in z['largas']) == m-1
    return z


def perforada(m, rng):
    C = [(x, y) for x, y in product(range(1, 8*m+1), repeat=2) if x%2 == 0 or y%2 == 0]
    E = []
    for x, y in C:
        L = []
        if 3 <= x <= 8*m-2 and 3 <= y <= 8*m-2:
            for u, v in [(1, 0), (0, 1), (-1, -1)]:
                q = next((x+d*u, y+d*v) for d in (1, 2) if (x+d*u, y+d*v) in C)
                L.append(C.index(q))
        E.append(L)
    capas = [[x, y, m] for x, y in product(range(2*m+1, 6*m+1, 2), repeat=2)]
    z = construir(C, [[rng.randint(1, 3)] for _ in C], E, capas=capas)
    assert len(C) == 48*m*m
    assert sum(len(L) == 3 for L in z['largas']) == 4*m*m*((3*m*m+3)//4)
    grado = Counter(i for L in z['largas'] if len(L) == 4 for i in L)
    for i, (x, y) in enumerate(C):
        if 5 <= x <= 8*m-4 and 5 <= y <= 8*m-4:
            assert grado[i] == 4
    return z


def controles():
    rng = Random(20270101)
    a = [cuadricula(m, s, rng) for m in range(5, 10) for s in range(1, 4)]
    b = [tres_haces(m, rng) for m in range(2, 12)]
    c = []
    for _ in range(160):
        n = rng.randint(6, 18)
        m = rng.randint(5, 8)
        C = rng.sample(list(product(range(m), repeat=2)), n)
        W = [[rng.randint(1, 4) for _ in range(rng.randint(1, 4))] for _ in C]
        s = list(accumulate(map(len, W), initial=0))
        E = [[] for _ in C]
        for p, L, _ in lugares(C):
            if p is not None:
                for fila in L:
                    if fila and rng.randrange(5):
                        q = rng.choice(fila)
                        E[p].append(rng.randrange(s[q], s[q+1]))
        c.append(construir(C, W, E))
    d = [perforada(m, rng) for m in range(1, 4)]
    for nombre, M in [('cuadrículas', a), ('tres haces', b), ('aleatorios', c), ('perforadas', d)]:
        print(nombre, len(M), 'maximales', sum(len(z['maximales']) for z in M),
              'mayor recta', max(len(f) for z in M for f in z['largas']))


if __name__ == '__main__':
    if sys.argv[1:] == ['--entrada']:
        print(json.dumps(construir(**json.load(sys.stdin))))
    else:
        controles()
