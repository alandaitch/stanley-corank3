"""Losa inicial. Construcción del núcleo y verificación de las proyecciones."""
import sys
from collections import Counter, defaultdict
from itertools import combinations, product, accumulate
from math import comb

sys.dont_write_bytecode = True
from control_prefijos_dobles import resolver


def puntos(d, q):
    return [v for v in product(range(q), repeat=d)
            if next((x for x in v if x), 0) == 1]


def plano(q):
    V = puntos(3, q)
    O = set(range(3, len(V)))
    # Las primeras tres posiciones deben ser las coordenadas proyectivas.
    V.sort(key=lambda v: sum(v))
    assert all(sum(v) == 1 for v in V[:3])
    lineas = []
    for a, b, c in V:
        lineas.append({i for i, (x, y, z) in enumerate(V) if (a*x+b*y+c*z) % q == 0})
    return O, lineas


def afin(q):
    V = sorted(product(range(q), repeat=3), key=lambda v: sum(v))
    assert V[0] == (0, 0, 0)
    X = {v: i for i, v in enumerate(V)}
    L = []
    for w in puntos(3, q):
        j = w.index(1)
        for v in V:
            if v[j] == 0:
                L.append({X[tuple((a+t*b) % q for a, b in zip(v, w))]
                          for t in range(q)})
    O = set(range(3, len(V)))
    for F in L:
        if F & {0, 1, 2} == {2}:
            O.remove(min(F & O))
    return O, L


def agregar(C, A, inicio, anchos):
    for e, r in A.items():
        B = Counter({inicio+e: r})
        for w in anchos:
            B.subtract({h+w: a for h, a in B.items()})
        C.update(B)


def objetivo(V, lineas, peso):
    n = sum(peso[i] for i in V)
    F = Counter()
    Z = Counter({0: 1})
    for L in lineas:
        A = L & V
        if len(A) >= 2:
            Z[n-sum(peso[i] for i in A)] -= 1
            F.update(A)
    for i in V:
        Z[n-peso[i]] += F[i]-1
    Z[n] -= sum(Z.values())
    return Z


def torre(F, C, k, w):
    M = max(F)
    T = [0, 0]+C+[0]*(M+1)
    b = 0
    H = []
    for j in range(M-1, 1, -1):
        f = sum(g > j for g in F)
        if T[j] >= k-max(0, j-1-w):
            b2 = f
        else:
            falta = T[j+1]-sum(max(0, g-j-1) for g in F)
            b2 = min(f, max(b, -((-falta)//(j+1))))
        H.extend(list(range(j, -1, -1))*(b2-b))
        H.extend([j]*(f-b2))
        b = b2
    c = sum(g > 1 for g in F)
    H.extend([1, 0]*(c-b))
    H.extend([0]*(len(F)-c))
    assert len(H) == sum(F)
    return H


def proyecciones(C, pi, tau, n, K, k, a, b, C0):
    # Orden primera cadena a la derecha, segunda a la izquierda.
    orden = [1]+list(range(2, len(C)))+[0]
    lista = [len(C[i])+1 for i in orden]
    lista[1:1] = [1]*(n-tau-1-sum(lista))
    Y = Counter()
    anterior = None
    planos = []
    for s in range(k+1):
        L = lista if s else pi
        t = 1 if s else tau
        d = sum(L)
        j = n-d-t
        assert d == n-tau-s and len(L) >= 2
        planos.extend([(d-L[0], d-L[-1])]*t)
        cortes = set(accumulate(L[:-1]))
        if anterior is not None:
            assert all(x in anterior or x+1 in anterior for x in cortes)
        anterior = cortes
        Z = Counter({0: 1, d: len(L)-1})
        Z.subtract(d-x for x in L)
        agregar(Y, Z, j, [t])
        if s == 0 or s == k:
            continue
        vivos = iter(i for i in orden if C[i][0] >= s)
        bajan = [j for j, x in enumerate(lista) if x > 1 and s in C[next(vivos)]]
        if bajan:
            for j in reversed(bajan):
                lista[j] -= 1
                if j != bajan[-1]:
                    lista.insert(j+1, 1)
        else:
            lista.remove(1)
    assert len(planos) == n-K
    assert all(x <= h and y <= w for (x, y), h, w in zip(planos, a, b))
    assert min(len(a), len(b)) >= len(planos)
    for p, alturas in enumerate((a, b)):
        for i, h in enumerate(alturas):
            if h > (alturas[i+1] if i+1 < len(alturas) else 0) and i+h < n-1:
                C0['defectos'] += 1
                assert i < len(planos) and planos[i][p] == h
    C0['pisos'] += k+1
    return Y


def criterio(O, L, extra, C0):
    n = len(O)
    R = [Counter() for _ in range(3)]
    borde = defaultdict(int)
    F = Counter()
    for recta in L:
        g = len(recta & O)
        if g >= 2:
            F[g] += 1
        lados = sorted(recta & {0, 1, 2})
        if len(lados) == 2:
            borde[tuple(lados)] = g
        elif len(lados) == 1 and g:
            R[lados[0]][g] += 1
    d, u, v = (borde[p] for p in combinations(range(3), 2))
    assert sum(comb(g, 2)*x for g, x in F.items()) == comb(n, 2)
    H = max(max(r) for r in R)
    tau = H-2-extra
    K = max(F)
    F[K] -= 1
    J = max(g for g in F if F[g])-2
    k = n-tau-K
    P, S, T = [sorted(r.elements(), reverse=True) for r in R]
    if tau < 2 or k <= J or min(len(P), len(S)) < 2:
        return
    orden = ([u] if u else [])+T+([v] if v else [])
    propios = set(accumulate(orden[:-1]))
    assert sum(orden) == n
    permitidos = {l for x in propios for l in range(max(1, x-tau), x+1)}
    gp, gq = P.pop(0), S.pop(0)
    wp, wq = gp-tau, gq-tau
    A = P.pop(0)
    P += [wp]+[x for x in (u, d) if x]
    S += [wq]+([v] if v else [])
    assert sum(P) == n-tau-A and sum(S) == n-tau-d
    s = max(1, max(P)-2, max(S)-2)
    if s > J or A < max(d, max(P), max(S)) or min(wp, wq) < 1:
        return
    l = wp
    pi = [wp]
    fin = n-tau-wq
    if wp > fin or wp not in permitidos:
        return
    while l < fin:
        salto = 2 if l+2 <= fin and l+2 in permitidos else 1
        l += salto
        if l not in permitidos:
            return
        pi.append(salto)
    pi.append(wq)
    assert all(propios.intersection(range(x, x+tau+1)) for x in accumulate(pi[:-1]))
    base = Counter(pi)
    T = [0]*2
    for c in range(2, K+1):
        D = sum(x for z, x in base.items() if z <= c < z+tau)
        D -= (len(pi)-1)*int(c < tau)
        T.append(sum(x for h, x in F.items() if h > c)-D)
    if min(T[2:J+2]) <= 0 or any(T[J+2:]):
        return
    E = K*k+comb(k, 2)-sum(i*t for i, t in enumerate(T))
    assert E == sum(F.values())+sum(x > 1 for x in pi)-1
    if E < k//2+comb(J, 2)+2*J+1:
        return
    demanda = [sum(T[i+1:]) for i in range(J+2)]
    for i in range(2, J+1):
        z = demanda[i]-k+i
        l = T[i]-2*i+1
        if z > 0 and (l < 2 or z > l+(i+1)*comb(l, 2)):
            return
    D = [r-sum(max(0, g-i-1) for g in P) for i, r in enumerate(demanda)]
    if D[s] < k:
        return
    fin = s+int(D[s+1] > k-s-1)
    if any(D[i-1]-D[i] < 2*i for i in range(2, fin+1)):
        return
    C0['criterio'] += 1
    C0['extremo largo'] += max(wp, wq) > 2
    C0['denso'] += int(H >= 20 and 5*sum(x for h, x in F.items() if h > H) >= 4*n
                       and 2*n >= K*K+4*K and all(r[H] >= 2 for r in R) and 1 not in (d, u, v))
    cadenas = resolver(k, K, demanda[1:J+1], s, Counter())
    H1 = torre(P, cadenas[1], k, K-s-2)
    H2 = [x for g in sorted(S, reverse=True) for x in reversed(range(g))]
    X = Counter()
    pes = (3, 5, 7)
    factor = 2
    for i, (g, h, final) in enumerate(((gp, H1, A), (gq, H2, d))):
        h[:0] = list(range(g-1, g-tau-1, -1))
        assert len(h) == n-final and h[-1] == 0
        assert all(y >= x-1 for x, y in zip(h, h[1:]))
        if final:
            h.extend(reversed(range(final)))
        assert len(h) == n
        esperado = Counter(x for F0 in L if i in F0 for x in range(len(F0 & O)))
        assert Counter(h) == esperado
        Z = Counter({0: 1, n*factor: -1})
        for x in h:
            Z[(n-x)*factor] += 1
            Z[(n-1-x)*factor] -= 1
        agregar(X, Z, sum(pes)-pes[i], [pes[i]])
    a, b = ([n-j-u for j, u in enumerate(h, 1)] for h in (H1, H2))
    for Hx in (a, b):
        assert min(Hx) >= 0
    if d:
        assert H2[n-d-1] == 0
    assert gp >= u and gq >= v
    assert a[0] <= n-u and b[0] <= n-v
    assert all(z == 0 for z in a[n-d:]+b[n-d:])
    assert not d or b[n-d-1] > 0
    Y = proyecciones(cadenas, pi, tau, n, K, k, a, b, C0)
    assert Y == objetivo(O, L, {a: 1 for a in O})
    C0['series núcleo'] += 1

    agregar(X, Counter({e*factor: t for e, t in Y.items()}), sum(pes), [])
    Z = Counter({0: 1, n*factor: len(orden)-1})
    Z.subtract((n-g)*factor for g in orden)
    agregar(X, Z, pes[0]+pes[1], [pes[2]])
    for (i, j), g in borde.items():
        agregar(X, Counter({0: 1}), pes[3-i-j], [pes[i], pes[j], factor*(n-g)])
    agregar(X, Counter({0: 1}), 0, pes)
    pesos = {i: factor for i in O} | dict(enumerate(pes))
    assert X == objetivo(set(pesos), L, pesos)
    C0['series completas'] += 1


if __name__ == '__main__':
    todos = Counter()
    for q in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43):
        O, L = plano(q)
        C = Counter()
        for j in range(min(10, q-2)):
            criterio(O, L, 0, C)
            if q >= 20 and j <= q//5-4:
                assert C['denso'] == j+1
            O.remove(min(O))
        print('Plano', q, sorted(C.items()))
        todos.update(C)
    for q in (5, 7, 11):
        O, L = afin(q)
        C = Counter()
        for j in range(4):
            criterio(O, L, 1, C)
            O.remove(min(O))
        print('Afín', q, sorted(C.items()))
        todos.update(C)
    print('Total', sorted(todos.items()))
