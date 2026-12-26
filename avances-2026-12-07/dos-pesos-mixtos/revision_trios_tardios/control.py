"""Verificación por subespacios, cortes, cajas y numerador."""
from collections import Counter
from math import comb
from random import Random


def rectas(q):
    # Los puntos 0,1 corresponden al infinito vertical y horizontal.
    # Después vienen las demás pendientes y los puntos afines.
    def punto(x, y):
        return q + 1 + x*q + y % q
    yield set(range(q+1))
    for a in range(q):
        yield {0} | {punto(a, y) for y in range(q)}
        for m in range(q):
            yield {m+1} | {punto(x, a + m*x) for x in range(q)}


def cola(T, i):
    return sorted([j for t in T for j in range(i, t)], reverse=True)


def pared(n, T, i):
    indices = cola(T, i)
    for t in sorted(T, reverse=True):
        indices.extend(reversed(range(min(i, t))))
    alturas = [n-s-j for s, j in enumerate(indices, start=1)]
    assert all(a >= b >= 0 for a, b in zip(alturas, alturas[1:]))
    return alturas


def modelo(n, K, P, S, Y, E, beta, r):
    k = n-K
    u = cola(P, 2)
    u += [1] * bool(u)
    u += [0]*(k-len(u))
    v = cola(S, 4)+cola(Y, 4)
    v += [3]*(k-len(v))
    B = [n-1-s-t for s, t in enumerate(v)]
    assert len(v) == len(u) == k
    l = u.copy()
    for s in range(1, k):
        if B[s]+1 < B[s-1] and (B[s]-u[s-1]) % 3 == 1:
            t = s-1
            while t >= 0 and u[t] == u[s-1]:
                l[t] += 1
                t -= 1
            t = s
            while t < k and u[t] < u[t-1]:
                l[t] += 1
                t += 1
    O = sum(l) - sum(u)
    assert E >= k+O+1 and E+2*beta >= 2*k+O+1
    assert all(x <= a <= b for x, a, b in zip(u, l, B))
    assert all(x-y in (0, 1) for x, y in zip(l, l[1:]))
    # Los cortes se representan como conjuntos.
    C = [set(range(max(1, a), b+1)) for a, b in zip(u, B)]
    inicial = r
    for s in reversed(range(k)):
        for a in range(l[s], B[s]-2, 3):
            if r:
                C[s].difference_update((a+1, a+2))
                l[s] += 3
                r -= 1
    assert not r
    forzados = 0
    for s in range(1, k):
        perdidos = [c for c in C[s] if {c,c+1}.isdisjoint(C[s-1])]
        if perdidos:
            assert perdidos == [l[s]+1] and B[s] == l[s]+2
            C[s].remove(l[s]+1)
            l[s] += 2
            forzados += 1
    assert forzados <= inicial < beta
    faltan = beta-forzados
    for s in range(k):
        for b in range(B[s]-1, l[s], -2):
            if faltan:
                C[s].remove(b)
                faltan -= 1
    assert not faltan
    for abajo, arriba in zip(C, C[1:]):
        assert all({c,c+1} & abajo for c in arriba)
    assert all(C)
    return C, O, forzados


def piezas(n, C, p, q, d):
    # Guardar anchuras en vez de exponentes.
    L = len(C)
    assert len(p) >= L and len(q) >= L
    assert len(q) == n-d and len(p) <= n-d
    if d:
        assert q[-1] > 0
    for s, F in enumerate(C):
        assert n-s-1-min(F) <= p[s] and max(F) <= q[s]
    for t, pared_t in enumerate((p, q)):
        for i, a in enumerate(pared_t):
            if a and (i+1 == len(pared_t) or pared_t[i+1] < a) and i+a < n-1:
                assert i < L
                assert a == (n-i-1-min(C[i]) if not t else max(C[i]))


def ideal(n, C, p, q, d, F, eje, w):
    a, b = 3, 5
    pts = [(a+w*c, b+w*(n-s-1-c), w*(s+1)) for s, A in enumerate(C) for c in A]
    pts += [(a, b+w*t, w*(s+1)) for s, t in enumerate(p) if t]
    pts += [(a+w*t, b, w*(s+1)) for s, t in enumerate(q) if t]
    pts += [(a, b, w*(n-d))]
    N = w*n+a+b
    # Reconstruir desde los sitios superiores.
    alturas = [[0]*N for _ in range(N)]
    for x,y,z in pts:
        if x+y+z == N:
            alturas[x-1][y-1] = z
    H = [0]*N
    for x in reversed(range(N-1)):
        for y in reversed(range(N-1-x)):
            z = max(alturas[x][y], alturas[x+1][y], alturas[x][y+1])
            alturas[x][y] = z
            H[x+y] += 1
            H[x+y+z] -= 1
    for x,y,z in pts:
        assert alturas[x-1][y-1] >= z
    # Multiplicar por (1-t)^2. H ya tiene un factor 1-t.
    num = [1]+[0]*(N-1)
    veces = Counter()
    for R in F:
        peso = sum(a if i == eje else b if i == 1-eje else w for i in R)
        num[N-peso] -= 1
        veces.update(R)
    for i, f in veces.items():
        num[N-(a if i == eje else b if i == 1-eje else w)] += f-1
    for j in range(N-2):
        assert num[j] == H[j] - 2*(H[j-1] if j else 0) + (H[j-2] if j>1 else 0)


def probar(F, Q, eje, datos, w):
    n = len(Q)
    d = len(next(R for R in F if {0,1} <= R))-2
    A = [len(R)-1 for R in F if eje in R and 1-eje not in R]
    S = [len(R)-1 for R in F if 1-eje in R and eje not in R]
    if d:
        A.append(d)
    if max(A) < max(S+[0]):
        return
    T = [len(R) for R in F if R.isdisjoint((0,1))]
    if max(T, default=0) < 5:
        return
    K = max(T+A)
    P = sorted(A)[:-1]
    Y = T.copy()
    if K > max(A):
        Y.remove(K)
        Y.append(max(A))
    k = n-K
    if k == 0:
        return
    D = [len(cola(S+Y,i)) for i in range(2,5)]
    if not D[1] >= k > D[2]:
        return
    E = sum(t>1 for t in P+S+Y)
    assert sum(comb(t,2) for t in P+S+Y) == comb(n,2)-comb(K,2)
    C, O, f = modelo(n,K,P,S,Y,E,D[0]-D[1],D[1]-k)
    p = pared(n,P,2)
    q = pared(n,S,4)
    piezas(n,C,p,q,d)
    if O and not datos['corrimiento']:
        print('Ejemplo con corrimiento', sorted(Q), eje, P, S, sorted(Y), O, f)
    if datos['ideal'] < 150 or O and datos['ideal'] < 250:
        ideal(n,C,p,q,d,F,eje,w)
        datos['ideal'] += 1
    datos['casos'] += 1
    datos['corrimiento'] += int(O>0)
    datos['pareja obligatoria'] += int(f>0)
    datos['corrimiento con pareja obligatoria'] += int(O*f>0)
    datos['K>A'] += int(K>max(A))
    datos['r>0'] += int(D[1]>k)
    datos['d>0'] += int(d>0)


def main():
    rng = Random(8128)
    for q in (5,7,11):
        lineas = list(rectas(q))
        datos = Counter()
        for i in range(4500):
            n = rng.randrange(2*q, 4*q+1)
            Q = set(rng.sample(range(2,q*q+q+1), n))
            R = Q | {0,1}
            F = [L & R for L in lineas if len(L & R) > 1]
            for eje in (0,1):
                probar(F,Q,eje,datos,1+i%2)
        print(q, sorted(datos.items()))


if __name__ == '__main__':
    main()
