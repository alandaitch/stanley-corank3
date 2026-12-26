"""Recorra todas las descomposiciones locales de canales. Python 3.10+."""
from collections import defaultdict, Counter
from itertools import permutations, product, combinations
from functools import cache
from math import atan2


@cache
def nivel(n):
    return tuple((x, y, n-x-y) for x in range(n+1) for y in range(n-x+1))


def red(n, sitios):
    # Vecinos más próximos con desempate lexicográfico.
    adj = defaultdict(set)

    def una(v, w):
        adj[v].add(w)
        adj[w].add(v)

    for v in sitios:
        for i in range(3):
            j, k = (i+1)%3, (i+2)%3
            lista = [w for w in sitios if w[i] < v[i] and w[j] >= v[j] and w[k] >= v[k]]
            if lista:
                w = min(lista, key=lambda w: (-w[i], w))
            else:
                z = list(v)
                z[j] += z[i]
                z[i] = 0
                w = tuple(z)
            una(v, w)
    for i in range(3):
        lado = sorted(v for v in nivel(n) if v[i] == 0)
        for v, w in zip(lado, lado[1:]):
            una(v, w)
    siguiente = {}
    for v, A in adj.items():
        orden = sorted(A, key=lambda w: atan2(w[1]-v[1], w[0]-v[0]))
        for j, w in enumerate(orden):
            siguiente[w, v] = v, orden[j-1]
    extremos = set(siguiente)
    caras = []
    izquierda = {}
    while extremos:
        v = min(extremos)
        ciclo = []
        while v in extremos:
            extremos.remove(v)
            ciclo.append(v)
            v = siguiente[v]
        assert v == ciclo[0]
        area = sum(p[0]*q[1]-q[0]*p[1] for p, q in ciclo)
        if area > 0:
            for e in ciclo:
                izquierda[e] = len(caras)
            caras.append(tuple(min(p[i] for p, q in ciclo) for i in range(3)))
        else:
            assert area == -n*n
    canales = []
    lados = []
    for (p, q), a in izquierda.items():
        b = izquierda.get((q, p))
        if b is not None and p > q:
            continue
        h = len(lados)
        lados.append((a, b))
        dx, dy, dz = [y-x for x, y in zip(p, q)]
        x = max(0, -dx, dy)
        terna = (x, x-dy, x+dx)
        d = max(terna)
        i, j = terna.index(d), terna.index(0)
        z = sum(terna)-d
        assert b is not None or not z
        canales.extend([(h, a, b, i)]*(d-z))
        canales.extend([(h, b, a, j)]*z)
    return [n-sum(b) for b in caras], lados, canales


def listas(M, canales):
    sal = [[[] for _ in range(3)] for _ in M]
    ent = [[[] for _ in range(3)] for _ in M]
    for k, (h, a, b, i) in enumerate(canales):
        sal[a][i].append(k)
        if b is not None:
            ent[b][i].append(k)
    return [(sal[v], ent[v]) for v in range(len(M))]

def color(S, E, p, q, orden):
    for u in permutations(S):
        if orden and tuple(sorted(u[:p])) != u[:p]:
            continue
        for v in permutations(E, q):
            if orden and tuple(sorted(v)) != v:
                continue
            t = tuple(zip((x for x in E if x not in v), u[p:]))
            yield u[:p], v, t


def opciones(SE, extremo=False):
    S, E = SE
    d = len(S[0])-len(E[0])
    assert all(len(X)-len(Y)==d for X, Y in zip(S, E))
    valores = [min(map(len, S))] if extremo else range(max(0, d), min(map(len, S))+1)
    for p in valores:
        q = p-d
        for partes in product(*(color(S[i], E[i], p, q, i==0) for i in range(3))):
            fuentes, pozos, pasos = zip(*partes)
            yield tuple(zip(*fuentes)), tuple(zip(*pozos)), sum(pasos, ())


def malla(h, A, Z, arcos):
    # Coordenadas al atravesar cada camino de la fuente al pozo.
    adj = defaultdict(list)
    for x, i in product(A, range(3)):
        y = arcos[x, i]
        if y is not None:
            adj[x].append((y, i, -1))
            adj[y].append((x, i, 1))
    inicio = min(A)
    pos = {inicio: (0, 0, 0)}
    pila = [inicio]
    while pila:
        v = pila.pop()
        for w, i, delta in adj[v]:
            t = list(pos[v])
            t[i] += delta
            t = tuple(t)
            if w not in pos:
                pos[w] = t
                pila.append(w)
            else:
                assert pos[w] == t
    origen = tuple(min(pos[x][i] for x in A) for i in range(3))
    for v, punto in pos.items():
        pos[v] = tuple(x-y for x, y in zip(punto, origen))
    assert {pos[x] for x in A} == set(nivel(h-1))
    assert {pos[x] for x in Z} == set(nivel(h-2))
    for x, i in product(A, range(3)):
        assert (arcos[x, i] is None) == (pos[x][i] == 0)


def controle(ops, M, E, C, stats):
    nodos = {}
    origen = {}
    llegada = {}
    transito = {}
    for v, (F, P, T) in enumerate(ops):
        assert len(F)+2*len(P)+len(T) == M[v]
        for grupo in F+P:
            nodos[grupo] = v
        for x in F:
            origen[x] = v
        for z in P:
            for e in z:
                llegada[e] = z
        transito.update(T)
    usados = set()
    arcos = {}
    caminos = defaultdict(set)
    adj = defaultdict(set)
    cruces = defaultdict(set)
    for x in origen:
        for i, a in enumerate(x):
            vistos = set()
            while True:
                assert a not in usados
                usados.add(a)
                caminos[x].add(a)
                lado, u, v, col = C[a]
                assert i == col and u not in vistos
                vistos.add(u)
                if a not in transito:
                    break
                a = transito[a]
            assert not (cruces[x] & (vistos-{origen[x]}))
            cruces[x].update(vistos-{origen[x]})
            z = llegada.get(a)
            arcos[x, i] = z
            if z is not None:
                assert v == nodos[z] and v not in vistos
                if v != origen[x]:
                    assert v not in cruces[x]
                    cruces[x].add(v)
                assert not (cruces[z] & vistos)
                cruces[z].update(vistos)
                adj[x].add(z)
                adj[z].add(x)
            else:
                assert v is None
    assert len(usados) == len(C)
    datos = []
    faltan = set(nodos)
    while faltan:
        base = faltan.pop()
        grupo = {base}
        pila = [base]
        while pila:
            y = pila.pop()
            for v in adj[y]-grupo:
                faltan.remove(v)
                grupo.add(v)
                pila.append(v)
        A = {x for x in grupo if x in origen}
        Z = grupo-A
        h = len(A)-len(Z)
        b = len(Z)
        assert h > 0 and h-1 <= b <= h*(h-1)//2
        stats[h, b] += 1
        if 2*b == h*(h-1):
            malla(h, A, Z, arcos)
        F = Counter(nodos[x] for x in A)
        P = Counter(nodos[z] for z in Z)
        T = Counter()
        D = Counter()
        entrar = Counter()
        salidas = [0]*3
        for x in A:
            for a in caminos[x]:
                lado, u, v, col = C[a]
                D[lado] += 1
                if v is None:
                    salidas[col] += 1
                else:
                    entrar[v, lado] += 1
                if a in transito:
                    T[v] += 1
        assert salidas == [h]*3
        L = F+P+P+T
        area = {v: m*m for v, m in L.items()}
        for (v, lado), k in entrar.items():
            area[v] -= k*D[lado]
        for v, s in area.items():
            p, q, r = F[v], P[v], T[v]
            assert s >= p*p+q*q+p*q+r*(p+q)
        assert sum(area.values()) == h*h
        D = Counter({k: d for k, d in D.items() if E[k][1] is not None})
        assert sum(L.values())-sum(D.values()) == h
        assert sum(m*m for m in L.values())-sum(d*d for d in D.values()) == h*h
        datos.append((L, D, h))
    for (X, e, a), (Y, f, b) in combinations(datos, 2):
        assert sum(x*Y[v] for v, x in X.items())-sum(t*f[i] for i, t in e.items()) == a*b


if __name__ == "__main__":
    for n in range(3, 6):
        T = [x for x in nivel(n) if min(x)]
        total = 0
        stats = Counter()
        for mask in range(1, 1 << len(T)):
            sitios = [t for i, t in enumerate(T) if mask>>i&1]
            M, E, C = red(n, sitios)
            assert all(0 < sum(k == i for k, *resto in C) < min(M[a], M[b])
                       for i, (a, b) in enumerate(E) if b is not None)
            for ops in product(*(opciones(x) for x in listas(M, C))):
                controle(ops, M, E, C, stats)
                total += 1
        print("n", n, "redes", (1 << len(T))-1, "configuraciones", total)
        print("Componentes por peso y pozos", sorted(stats.items()))

    for n in range(6, 25, 3):
        T = [x for x in nivel(n) if min(x) and (x[0]-x[1])%3]
        M, E, C = red(n, T)
        assert all(0 < sum(k == i for k, *_ in C) < min(M[a], M[b])
                   for i, (a, b) in enumerate(E) if b is not None)
        ops = [next(opciones(x, True)) for x in listas(M, C)]
        stats = Counter()
        controle(ops, M, E, C, stats)
        print("Complemento, n", n, sorted(stats.items()))
