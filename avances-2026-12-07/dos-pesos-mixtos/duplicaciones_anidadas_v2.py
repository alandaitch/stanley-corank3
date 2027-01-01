"""DANX1–2. Python 3.10 o posterior, con aserciones y -B."""
from bisect import bisect_left
from collections import Counter
from itertools import accumulate, combinations
from random import Random
from asignar_tres_rayos import verificar


def equilibrar(M, w, alta):
    n = len(M)
    S = sum(w[x]+w[y] for x, y in M)
    L = [(n*(w[x]+w[y])-S, (x, y)) for x, y in M]
    H = max(d for d, _ in L)-min(d for d, _ in L)
    P = sorted(t for t in L if t[0] > 0)
    N = [t for t in L if t[0] <= 0]
    t, salida = 0, []
    while P or N:
        d, par = P.pop() if P and P[-1][0]+t <= H else N.pop()
        t += d
        assert 0 <= t <= H
        salida.append(par)
    assert t == 0
    return salida if alta else salida[::-1]


def construir(w, partes, pares, recta, controlar=True):
    """La primera parte es T en su orden de inserción. Las capas vienen de dentro afuera."""
    assert sorted(x for A in partes for x in A) == list(range(len(w)))
    assert all(type(v) == int and v > 0 for v in w)
    assert len(partes) >= 2 and partes[0] and (not recta or len(partes[0]) == 3)
    R = 0
    ternas = [tuple(partes[0])] if recta else []
    for i in range(len(partes)-1, 0, -1):
        A = partes[i]
        assert len(A) and len(A) % 4 == 0
        lo, hi = min(w[x] for x in A), max(w[x] for x in A)
        assert lo >= 4*R
        R += hi-lo
        for H in partes[:i]:
            for t in H:
                M = pares[i, t]
                assert sorted(x for p in M for x in p) == sorted(A)
                ternas.extend((t, x, y) for x, y in M)
    if recta:
        a, b, c = (w[t] for t in partes[0])
        assert min(a,b) >= 4*R
    else:
        assert all(w[t] >= 4*R for t in partes[0][:-1])

    grupos = {x: {} for x in range(len(w))}
    for L in ternas:
        for t in L:
            u, v = [x for x in L if x != t]
            assert u not in grupos[t] and v not in grupos[t]
            grupos[t][u], grupos[t][v] = v, u

    orden = [partes[0]]
    casos = Counter()
    def lista(i, t, alta):
        return equilibrar(pares[i, t], w, alta)

    for i, A in enumerate(partes[1:], 1):
        x = max(A, key=lambda y: w[y])
        V = lista(i, orden[i-1][0], False)[::-1]
        k = len(V)//2
        u = [j for B in V[:k] for j in B]
        v = [j for B in V[k:] for j in B]
        if x in v:
            casos[1] += 1
            v.remove(x)
        else:
            casos[2] += 1
            u.remove(x)
            u.append(v.pop(0))
        # En la lectura original la derecha crece por el principio
        # y la izquierda crece por el final.
        O = []
        for j, y in enumerate(u):
            O.append(y)
            if j < len(v):
                O.append(v[-1-j])
        orden.append(O+[x])
        assert sorted(orden[-1]) == sorted(A)

    filas = []
    for i in range(len(orden)-1, -1, -1):
        izq, der = [], []
        for r, t in enumerate(orden[i]):
            final = recta and i == 0 and r == 2
            alta = r % 2 == 1
            F = []
            for j in range(len(orden)-1, i, -1):
                L = lista(j, t, alta)
                k = len(L)//2
                F = L[:k]+F+L[k:]
            V = F+[tuple(orden[0][:2])] if final else izq+F+der
            filas.append((t, V))
            if alta:
                izq = izq+[(t,)]
            else:
                der = [(t,)]+der

    N = sum(w)
    previos = set()
    S = 0
    sitios = set()
    viejos = []
    for t, V in filas:
        assert t not in previos and sorted(x for B in V for x in B) == sorted(previos)
        for B in V:
            x = B[0]
            y = grupos[t].get(x)
            assert B == ((x, y) if y in previos else (x,))
        C = list(accumulate((sum(w[x] for x in B) for B in V), initial=0))
        if recta and t == orden[0][2]:
            # En la rama con herencia se guardan aquí solo las esquinas nuevas.
            z = len(partes[1])//4
            f = [w[x]+w[y] for x, y in V[:-1]]
            L = sum(f)
            A = f[:z]+f[-z:]
            p, q = min(A), max(A)
            assert f[-1] == q
            if q > b:
                casos['herencia'] += 1
                C = [0]+[b+j for j in list(accumulate(f, initial=0))[:-1]]+[S]
                assert viejos[-2] == L > C[-2]
                assert (N-L-a, L, a) in sitios
                viejos = viejos[:-2]+viejos[-1:]
            elif p > 4*(max(w[x] for x in partes[1])-min(w[x] for x in partes[1])):
                casos['rotación'] += 1
                C = list(accumulate([q]+f[:-1]+[a+b], initial=0))
            else:
                casos['subconjunto'] += 1
                R1 = sum(max(w[x] for x in J)-min(w[x] for x in J) for J in partes[2:])
                H = viejos[z]
                libre = {0: []}
                for j, u in enumerate(A):
                    libre.update({k+u: v+[j] for k, v in libre.items()})
                y = min(k for k in libre if k >= H+4*R1)
                assert H+4*R1 <= y <= H+b
                J = set(libre[y])
                G = ([u for j, u in enumerate(A) if j in J]+f[z:-z]
                     +[u for j, u in enumerate(A) if j not in J]+[a+b])
                C = list(accumulate(G, initial=0))
        assert C[-1] == S
        if viejos:
            for viejo in viejos:
                assert C[bisect_left(C, viejo)] <= viejo+anterior
        sitios.update((N-S, b, S-b) for b in C[1:-1])
        anterior, viejos = w[t], C
        S += w[t]
        previos.add(t)
    assert len(sitios) == (len(w)-1)*(len(w)-2)//2-len(ternas)
    if controlar:
        verificar(w, ternas, sitios)
    return casos, len(sitios), sitios, ternas


def probar(tamanos, recta, modo, rng, ejemplo=False):
    partes = []
    m = 0
    for n in tamanos:
        partes.append(list(range(m, m+n)))
        m += n
    pares = {}
    for i in range(1, len(partes)):
        A = partes[i][:]
        T = list(range(A[0]))
        if modo != 'binario':
            rng.shuffle(A)
            rng.shuffle(T)
        n = len(A)-1
        for h, t in enumerate(T):
            if modo == 'binario':
                x = t+1
                M = [(A[u], A[u ^ x]) for u in range(n+1) if u < (u ^ x)]
            else:
                M = [(A[n], A[h])]
                M += [(A[(h-j) % n], A[(h+j) % n]) for j in range(1, n//2+1)]
            rng.shuffle(M)
            pares[i, t] = M
    if modo == 'distintos':
        U = list(range(1, m+1))
        rng.shuffle(U)
        w = [5*m*len(partes)+u for u in U]
        if recta:
            w[:3] = [8*m*len(partes)+k for k in range(3)]
        assert len(set(w)) == m
    elif modo == 'frontera':
        w = [0]*m
        R = 0
        for I in reversed(partes[1:]):
            t = max(1,4*R)
            for i in I:
                w[i] = t+rng.randrange(2)
            w[I[0]], w[I[1]] = t, t+1
            R += 1
        for i in partes[0]:
            w[i] = 4*R
        w[partes[0][-1]] = 1
    elif modo == 'rotación':
        w = [2]*m
        for i in partes[0]:
            w[i] = 4
    elif modo == 'unitario':
        w = [1]*m
    else:
        k = len(partes)-1
        w = [4*k+rng.randrange(2) for _ in range(m)]
        if recta:
            w[:3] = [4*k, 6*k+2, rng.randint(1, 40)]
    a, b, sitios, ternas = construir(w, partes, pares, recta, modo != 'distintos')
    if ejemplo:
        return w, sitios, ternas
    return a, b


def ensayos():
    rng = Random(110227)
    for modo in ('unitario', 'circular', 'binario', 'distintos', 'frontera', 'rotación'):
        casos, total, k = Counter(), 0, 0
        for recta in (True, False):
            for tamanos in ([3, 4], [3, 4, 8], [3, 4, 8, 16], [3, 4, 8, 16, 32],
                            [3, 8, 16], [3, 4, 12, 20], [5, 8, 20], [1, 4, 12]):
                if recta and tamanos[0] != 3:
                    continue
                if modo == 'binario' and sum(tamanos) not in (7, 15, 31, 63):
                    continue
                for _ in range(3):
                    c, v = probar(tamanos, recta, modo, rng)
                    casos.update(c)
                    total += v
                    k += 1
        print('Cierres', [casos[x] for x in ('herencia', 'rotación', 'subconjunto')])
        assert casos[1] and casos[2]
        print(modo, 'ensayos', k, 'uniones', casos[1], casos[2], 'sitios', total)


if __name__ == '__main__':
    ensayos()
