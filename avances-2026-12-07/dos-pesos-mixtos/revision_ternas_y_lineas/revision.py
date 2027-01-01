"""Control de TELX sobre listas y todas las filas de centros. Python 3.10 o posterior, -B."""
from collections import Counter, defaultdict
from itertools import accumulate, combinations_with_replacement
from random import Random

rng = Random(210127)
cuenta = Counter()


def perfil(W):
    return list(accumulate(W, initial=0))


def terna(D):
    # D es un diccionario de tres listas de masas.
    q = len(next(iter(D.values())))//2
    C = {u: sorted(V, reverse=True) for u, V in D.items()}
    h = min(C, key=lambda u: sum(C[u][:q]))
    f, k = [u for u in C if u != h]
    F, G, H = C[f], C[h][q:]+C[h][:q], C[k][::-1]
    assert all(a >= b >= c for a, b, c in zip(map(int, perfil(F)), perfil(G), perfil(H)))
    return [('F', f, F), ('G', h, G), ('H', k, H)]


def listas():
    for n in range(2, 10):
        grupos = defaultdict(list)
        for X in combinations_with_replacement(range(4), n):
            grupos[sum(X)].append(X)
        for familia in grupos.values():
            for tres in combinations_with_replacement(familia, 3):
                terna(dict(enumerate(tres)))
                cuenta['listas'] += 1


def emparejamientos(n, pesos, centros):
    # Factorización circular restringida a las filas de T.
    Z = rng.sample(range(n), n)
    for i in rng.sample(range(n-1), centros):
        A = [(Z[i], Z[-1])]
        A += [(Z[(i+j) % (n-1)], Z[(i-j) % (n-1)]) for j in range(1, n//2)]
        yield [pesos[u]+pesos[v] for u, v in A]


def numerador(S):
    # Restar solapamientos sumando por franjas de columnas.
    antiguo = 0
    N = Counter()
    for x, y in sorted(S):
        N[antiguo] += 1
        N[x] -= 1
        N[antiguo+y] -= 1
        N[x+y] += 1
        antiguo = x
    return N


def verificar(B, d, delta, estilo):
    T = sorted(set().union(*B))
    n = len(T)
    assert T == list(range(n))
    tam = []
    for i in range(d):
        tam.append(4*((n+sum(tam)+4)//4))
    m = sum(tam)//2
    M = max(m*delta, 1)
    def punto(preferencia):
        if preferencia:
            return M+delta
        return M+rng.randrange(delta+1)
    w = [punto(estilo == 1) for _ in T]
    C = [[] for _ in T]
    for k in tam:
        W = [punto(estilo == 2) for _ in range(k)]
        for h, A in enumerate(emparejamientos(k, W, n)):
            C[h].append(A)
    D = {h: sum(C[h], []) for h in T}
    L = sum(D[0])
    assert all(sum(D[h]) == L for h in T)
    def masa(X):
        return sum(w[u] for u in X)
    izq, der = [], []
    reflejo = False
    preparar = True
    S = set()
    antiguos = set()
    for j, bloque in enumerate(B):
        previo = list(antiguos & bloque)
        assert len(previo) < 2
        if previo:
            assert previo[0] in B[j-1]
        nuevos = sorted(bloque-antiguos)
        rng.shuffle(nuevos)
        plan = []
        if preparar:
            h = nuevos.pop()
            if j == 0:
                E = []
                for A in reversed(C[h]):
                    Y = sorted(A)
                    b = len(A)//2
                    E = Y[:b]+E+Y[b:]
            else:
                E = sorted(D[h])
            plan.append(('E', h, E))
        nuevos.sort(key=lambda i: max(D[i]))
        while len(nuevos) >= 3:
            plan.extend(terna({i: D[i] for i in nuevos[:3]}))
            nuevos = nuevos[3:]
        for r, h in enumerate(nuevos):
            plan.append(('FG'[r], h, sorted(D[h], reverse=not r)))
        assert plan
        P, Q = masa(izq), masa(der)
        for clase, h, Y in plan:
            extra = []
            if clase == 'G':
                extra = previo[-1:]
            if clase == 'H':
                if Y[-1] > masa(previo[-2:]):
                    extra = previo[-2:]
                    cuenta['H_continuada'] += 1
                else:
                    cuenta['H_ordinaria'] += 1
            a = masa(previo)-masa(extra)
            e = masa(extra)
            assert h not in antiguos
            assert sorted(izq+previo+der) == sorted(antiguos)
            assert sorted(Y) == sorted(D[h])
            total = L+masa(antiguos)
            # Cortes laterales leídos desde cada extremo y tramo central.
            N = {(x, total-x) for x in perfil(w[i] for i in izq)[1:]}
            N |= {(total-y, y) for y in perfil(w[i] for i in reversed(der))[1:]}
            for x in perfil(Y)[:-1]:
                if x+e > 0:
                    N.add((P+x+e, Q+L+a-x))
            if a:
                N.add((P+L, Q+a))
            if reflejo:
                N = {(y, x) for x, y in N}
            U = sorted(N)
            assert all(x < u and y > v for (x, y), (u, v) in zip(U, U[1:]))
            assert all(any(x <= u and y <= v for u, v in U) for x, y in S)
            for x, y in N:
                if x+y != total:
                    assert x+y < total and (x, y) in S
                    cuenta['heredadas'] += 1
            grupos = D[h]+[w[i] for i in izq+der]+([masa(previo)] if previo else [])
            objetivo = Counter({0: 1, total: len(grupos)-1})
            objetivo.subtract(total-g for g in grupos)
            assert numerador(N) == objetivo
            cuenta['filas'] += 1
            S = N
            antiguos.add(h)
            previo.append(h)
        if j+1 < len(B):
            comun = B[j+1] & bloque
            assert len(comun) <= 1
            preparar = clase == 'F'
            izquierda = {previo[-1]} if preparar else set(extra)
            derecha = bloque-izquierda
            izq += sorted(izquierda-comun, reverse=True)
            der = sorted(derecha-comun)+der
            cuenta['salida_'+clase] += 1
            if comun & izquierda:
                izq, der = der[::-1], izq[::-1]
                reflejo = not reflejo
                preparar = not preparar
                cuenta['reflexiones'] += 1
    assert antiguos == set(T)
    cuenta['pilas_T'] += 1


def bloques():
    for n in range(3, 18):
        yield [set(range(n))]
    for j in range(100):
        B = []
        n = 0
        for _ in range(2+j % 4):
            s = rng.choice((1, 3, 4, 5, 6, 8))
            P = set()
            if B and s > 1 and rng.randrange(4):
                P.add(rng.choice(sorted(B[-1])))
            nuevos = s-len(P)
            B.append(P | set(range(n, n+nuevos)))
            n += nuevos
        yield B


if __name__ == '__main__':
    listas()
    for B in bloques():
        for d in (1, 2):
            for delta, estilo in ((0, 0), (1, 0), (2, 1), (5, 2)):
                verificar(B, d, delta, estilo)
    print(dict(cuenta))
