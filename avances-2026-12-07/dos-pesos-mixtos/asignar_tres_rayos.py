"""Control de ATRX1 y ATRX2. Python 3.10 o posterior, con aserciones y -B."""
from collections import Counter
from itertools import accumulate, combinations, product, permutations
from random import Random
import json
import sys

I = range(3)
O = (0, 0, 0)
BASE = [(0, 0), (1, 2), (2, 1), (3, 7), (4, 9), (5, 3), (6, 8), (7, 4), (9, 5)]
T = [(0, 1, 2), (0, 3, 5), (1, 3, 7), (2, 4, 5), (3, 4, 6),
     (0, 4, 7), (1, 4, 8), (5, 6, 7), (2, 6, 8)]


def lugares(C):
    puntos = set(map(tuple, C))
    assert len(puntos) == len(C)
    for (x, y), (u, v) in product(C, repeat=2):
        puntos.update(((x, v), (x, x-u+v), (y+u-v, y)))
    for X, Y in sorted(puntos):
        origen = None
        rayos = [[], [], []]
        fijos = [[], [], []]
        for p, (x, y) in enumerate(C):
            d = (X-x, Y-y, 0)
            U = [i for i in I if d[i] == max(d)]
            if len(U) == 3:
                origen = p
            elif len(U) == 2:
                rayos[3-sum(U)].append(p)
            else:
                fijos[U[0]].append(p)
        if origen is not None or sum(map(bool, rayos)) >= 2:
            yield origen, rayos, fijos


def esquinas(b, M, d):
    for i, j, k in permutations(I):
        u = list(b)
        u[i] += M-d[i]
        u[j] += d[i]
        yield tuple(u)


def central(b, L, w, A):
    # A es una anticadena de posiciones. L ya está en el orden del cruce.
    P = [list(accumulate((w[t] for t in Q), initial=0)) for Q in L]
    D = [p[-1] for p in P]

    def imagen(u):
        return tuple(b[i]+D[(i+1)%3]-u[(i+1)%3]+u[i-1] for i in I)

    for t, s in combinations(A, 2):
        assert any(t[i] < s[i] for i in I) and any(t[i] > s[i] for i in I)
    for t in A:
        for v in product((0, 1), repeat=3):
            if 0 < sum(v) < 3:
                yield imagen([P[i][t[i]+v[i]] for i in I])
    for k in I:
        i, j = (k+1)%3, (k+2)%3
        for a, c in product(range(len(L[i])), range(len(L[j]))):
            if any(t[i] == a and t[j] == c for t in A):
                continue
            h = max((t[k]+1 for t in A if t[i] >= a and t[j] >= c), default=0)
            for s, t in product((0, 1), repeat=2):
                u = [0, 0, 0]
                u[i], u[j], u[k] = P[i][a+s], P[j][c+t], P[k][h]
                yield imagen(u)


def uniforme(b, F, w):
    if len(F) == 1:
        yield from esquinas(b, w[F[0]], O)
        return
    j = len(F)//2
    L = [[], F[:j], F[j:]]
    yield from central(b, L, w, [])
    for i in (1, 2):
        a = list(b)
        a[i] += sum(w[t] for t in L[3-i])
        yield from uniforme(a, L[i], w)


def verificar(w, lineas, R):
    n = sum(w)
    assert all(min(v) > 0 and sum(v) == n for v in R)
    cubiertas = set()
    for L in lineas:
        for par in combinations(sorted(L), 2):
            assert par not in cubiertas
            cubiertas.add(par)
    largas = [sorted(L) for L in lineas if len(L) > 2]
    todas = list(lineas)
    todas.extend(U for U in combinations(range(len(w)), 2) if U not in cubiertas)
    T0 = 1-len(w)+sum(len(L)-1 for L in todas)
    assert T0 == len(R) and T0 > 0
    num = Counter({0: 1, n: -T0})
    for a in w:
        num[n-a] -= 1
    for L in todas:
        num[n-sum(w[t] for t in L)] -= 1
        for t in L:
            num[n-w[t]] += 1

    # Sección por altura del tercer eje. Barrido de x decreciente.
    entrada = [[] for _ in range(n+1)]
    for x, y, z in R:
        entrada[x].append((y, z))
    delta, alturas = [0]*(n+1), [0]*(n+1)
    for x in range(n, 0, -1):
        for y, z in entrada[x]:
            alturas[y] = max(alturas[y], z)
        z = 0
        for y in range(n-x, 0, -1):
            z = max(z, alturas[y])
            if z:
                delta[x+y-2] += 1
                delta[x+y-2+z] -= 1
    h = list(accumulate(delta))
    s = h
    for _ in I:
        s = [a-b for a, b in zip(s, [0]+s)]
    assert s == [num[i] for i in range(n+1)]
    return dict(pesos=w, largas=sorted(largas), h=h[:n-2],
                maximales=[[u-1 for u in t] for t in sorted(R)])


def construir(centros, pesos, ternas=None):
    """Clases uniformes en los centros sin rayos entrantes. Órdenes inverso, directo, directo."""
    assert len(centros) == len(pesos) and all(pesos)
    w = [a for fila in pesos for a in fila]
    assert all(isinstance(a, int) and a > 0 for a in w)
    W = list(map(sum, pesos))
    s = list(accumulate(map(len, pesos), initial=0))
    clases = [list(range(i, j)) for i, j in zip(s, s[1:])]
    pedidos = None if ternas is None else {tuple(sorted(t)) for t in ternas}
    V, lineas = set(), []
    for p, rayos, fijos in lugares(centros):
        b = tuple(sum(W[t] for t in f) for f in fijos)
        L = [[t for g in fila for t in clases[g]] for fila in rayos]
        L[0].reverse()
        if p is not None:
            if not any(L):
                V.update(uniforme(b, clases[p], w))
                continue
            assert all(len(f) <= 1 for f in L)
            lineas.append(clases[p]+[t for f in L for t in f])
            d = [sum(w[t] for t in f) for f in L]
            V.update(esquinas(b, W[p]+sum(d), d))
            continue
        A = []
        h = (sum(map(len, L))-3)//2
        for t in product(*(range(len(f)) for f in L)):
            e = tuple(sorted(L[i][t[i]] for i in I))
            if (sum(t) == h if pedidos is None else e in pedidos):
                if pedidos is not None:
                    pedidos.remove(e)
                A.append(t)
                lineas.append(e)
        V.update(central(b, L, w, A))
    assert not pedidos
    return verificar(w, lineas, {u for u in V if min(u) > 0})


def familia(pesos):
    m = len(pesos[0])
    assert len(pesos) == 9 and all(len(f) == m for f in pesos)
    datos = construir(BASE, pesos)
    h = (3*m-3)//2
    esperadas = [[c*m+i, a*m+j, b*m+(m-1-k)]
                 for c, a, b in T for i, j in product(range(m), repeat=2)
                 if 0 <= (k := h-i-j) < m]
    assert datos['largas'] == sorted(esperadas)
    assert len(esperadas) == 9*((3*m*m+3)//4)
    return datos


def rango(n, lista):
    tabla = {}
    for e in lista:
        fila = {i: 1 for i in e}
        while fila:
            i = min(fila)
            a = fila[i]
            if i not in tabla:
                tabla[i] = {j: v*a % 3 for j, v in fila.items()}
                break
            for j, v in tabla[i].items():
                u = (fila.get(j, 0)-a*v) % 3
                if u:
                    fila[j] = u
                else:
                    fila.pop(j, None)
    return len(tabla)


def controles():
    rng = Random(1012027)
    total = casos = 0
    for m in range(1, 17):
        for modo in range(3):
            w = [[(1 if modo == 0 else rng.randint(1, 2+4*modo))
                  for _ in range(m)] for _ in range(9)]
            z = familia(w)
            assert rango(9*m, z['largas']) == 9*m-1
            total += len(z['maximales'])
            casos += 1
    print('ATRX2, pruebas', casos, 'maximales', total)
    total = casos = 0
    for m in range(1, 10):
        # Tres rayos en (0,0). Las clases de los extremos son individuales.
        C = [(0, 0), (3, 0), (0, 4), (-1, -1), (2, 1), (-4, 3)]
        z = construir(C, [[rng.randint(1, 7) for _ in range(m)]]+
                      [[rng.randint(1, 7)] for _ in range(5)])
        assert max(map(len, z['largas'])) == m+3
        total += len(z['maximales'])
        casos += 1
    print('Centros con tres rayos, pruebas', casos, 'maximales', total)
    total = casos = cuatro = 0
    for _ in range(240):
        n = rng.randint(6, 16)
        centros, conteos = [], [Counter() for _ in I]
        while len(centros) < n:
            x, y = rng.randrange(n), rng.randrange(n)
            d = (x, y, x-y)
            if (x, y) in centros or any(conteos[i][d[i]] >= 2 for i in I):
                continue
            centros.append((x, y))
            for i in I:
                conteos[i][d[i]] += 1
        entradas = {p for q, L, _ in lugares(centros) if q is not None for U in L for p in U}
        pesos = [[rng.randint(1, 8) for _ in range(1 if p in entradas else rng.randint(1, 4))]
                 for p in range(n)]
        z = construir(centros, pesos)
        elegidas = [L for L in z['largas'] if len(L) == 3 and rng.randrange(2)]
        fijas = {tuple(sorted([g for F in L for g in F]+[p]))
                 for p, L, _ in lugares(centros) if p is not None and sum(map(len,L)) == 2}
        ids = [i for i, f in enumerate(pesos) for _ in f]
        elegidas = [L for L in elegidas if len({ids[t] for t in L}) == 3
                    and tuple(sorted(ids[t] for t in L)) not in fijas]
        y = construir(centros, pesos, elegidas)
        assert all(L in z['largas'] for L in y['largas'])
        for datos in (z, y):
            casos += 1
            total += len(datos['maximales'])
            cuatro += sum(len(L) >= 4 for L in datos['largas'])
    print('Ensayos aleatorios', casos, 'maximales', total, 'rectas de tamaño >= 4', cuatro)


if __name__ == '__main__':
    if sys.argv[1:] == ['--entrada']:
        print(json.dumps(construir(**json.load(sys.stdin))))
    elif sys.argv[1:] == ['--familia']:
        print(json.dumps(familia(json.load(sys.stdin))))
    else:
        controles()
