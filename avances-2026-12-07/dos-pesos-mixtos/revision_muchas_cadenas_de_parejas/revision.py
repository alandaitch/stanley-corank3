"""Revisión independiente MCPX1 y MCPX2 con Python 3.10 o posterior y -B."""
from collections import Counter
from itertools import accumulate, combinations, combinations_with_replacement, permutations
from random import Random

R = Random(1000127)
tot = Counter()


def filas(q):
    # Asignar cada pareja a partir de sus coordenadas.
    F = [[] for i in range(2*q-1)]
    for x, y in combinations(range(2*q), 2):
        a, b = x % q, y % q
        t = ((a+b) % q if x//q == y//q or a == b else q-1+(b-a) % q)
        F[t].append((x, y))
    for t, f in enumerate(F):
        assert sorted(x for p in f for x in p) == list(range(2*q))
        if t < q:
            assert {x % q+y % q for x, y in f} <= {t, t+q}
    tot['parejas'] += q*(2*q-1)
    return F


def dependencia(q, w, F):
    assert len(set(w)) == 4*q-1
    grupos = [[] for _ in range(2*q-1)]
    for f in F:
        for x, y in f:
            grupos[x % q+y % q].append(w[x]+w[y])
    anterior = max(w[2*q:])
    for g in grupos:
        assert anterior < min(g)
        anterior = max(g)
    tot['pesos'] += 1


def steiner(q, F):
    n = 4*q-1
    A = [(2*q+i, x, y) for i, f in enumerate(F) for x, y in f]
    if q == 7:
        for i in range(13):
            A += [tuple(2*q+(x+i) % 13 for x in T) for T in ((0, 1, 4), (0, 2, 7))]
    else:
        assert not q & (q-1)
        for i, j in combinations(range(1, 2*q), 2):
            if i ^ j > j:
                A.append((2*q+i-1, 2*q+j-1, 2*q+(i ^ j)-1))
    assert Counter(p for a in A for p in combinations(sorted(a), 2)) == Counter(combinations(range(n), 2))
    tot['sistemas'] += 1
    tot['ternas_steiner'] += len(A)


def numerador(q, w, F):
    # Enumerar soportes que generan el rango tres con T uniforme.
    n = len(w)
    N = sum(w)
    triples = {(x, y, 2*q+i) for i, f in enumerate(F) for x, y in f}
    por_grado = Counter()
    for k in range(3, n+1):
        for A in combinations(range(n), k):
            if A in triples:
                continue
            tot['soportes'] += 1
            # t^(N-w(A)) por el producto de los 1-t^w_i.
            for l in range(k+1):
                for B in combinations(A, l):
                    por_grado[N-sum(w[i] for i in B)] += (-1)**(k-l)
    for T in combinations_with_replacement(range(n), 3):
        assert por_grado[N-sum(w[i] for i in T)] == -int(T in triples)
    tot['numeradores'] += 1


def sumas(w):
    bajos = {sum(w[i] for i in P) for k in (1, 2)
             for P in combinations_with_replacement(range(len(w)), k)}
    altos = set()
    for P in combinations_with_replacement(range(len(w)), 3):
        s = sum(w[i] for i in P)
        assert s not in altos
        altos.add(s)
    assert max(bajos) < min(altos)
    tot['sumas_triples'] += len(altos)


def cadenas(q, w, F):
    # Registrar alcanzabilidad por estados ordenados y conjuntos de filas.
    n = len(F)
    d = max(w[2*q:])
    estados = []
    for i, f in enumerate(F):
        for u in sorted(set(permutations(w[x]+w[y] for x, y in f))):
            estados.append((1 << i, tuple(accumulate(u, initial=0))))
    cortes = {0}
    criticos = (1 << q)-1
    for signo in (1, -1):
        filas_posibles = set()
        dp = [{b} for b, a in estados]
        orden = sorted(range(len(estados)), key=lambda i: signo*sum(estados[i][1]))
        for i in orden:
            b, origen = estados[i]
            filas_posibles.update(dp[i])
            for j, (c, siguiente) in enumerate(estados):
                if b == c:
                    continue
                tot['comparaciones'] += 1
                posible = all(any(0 <= signo*(y-x) <= d for y in siguiente) for x in origen)
                assert posible == all(0 <= signo*(y-x) <= d for x, y in zip(origen, siguiente))
                if posible:
                    # Los dos esquemas tienen masas de parejas distintas entre filas
                    # reservadas, pero las filas auxiliares del primero pueden coincidir.
                    if origen == siguiente:
                        continue
                    assert signo*sum(origen) < signo*sum(siguiente)
                    dp[j].update(z | c for z in dp[i] if not z & c)
        # Cierre bajo permutaciones de filas idénticas consecutivas.
        for i in range(n):
            iguales = set()
            S = {P for b, P in estados if b == (1 << i)}
            for c, Q in estados:
                if Q in S:
                    iguales.add(c)
            for a in iguales:
                filas_posibles.update(x | a for x in list(filas_posibles) if x & (1 << i))
        assert max((x & criticos).bit_count() for x in filas_posibles) <= 3
        cortes |= filas_posibles
    for k in range(1, n+1):
        if (1 << n)-1 in cortes:
            print('q', q, 'estados', len(estados), 'mínimo de cadenas', k)
            assert 3*k >= q
            return
        cortes = {a | b for a in cortes for b in cortes if not a & b}
        # Solo se utiliza esta iteración para el paso de una a dos cadenas.
        assert k == 1
    raise AssertionError


if __name__ == '__main__':
    for q in range(2, 81):
        F = filas(q)
        n = 4*q-1
        M = 5*q
        w = [M+3*(i % q)+i//q for i in range(2*q)]+[M+3*q+i for i in range(2*q-1)]
        L = 4**n
        M = 10*q*L
        Z = R.sample(range(n), n)
        W = [M+L*((i % q) if i < 2*q else 0)+4**Z[i] for i in range(n)]
        for pesos in (w, W):
            dependencia(q, pesos, F)
            if q <= 5:
                cadenas(q, pesos, F)
        if q <= 20:
            sumas(W)
        if q <= 3:
            numerador(q, W, F)
        if q == 7 or not q & (q-1):
            steiner(q, F)
    print(dict(tot))
