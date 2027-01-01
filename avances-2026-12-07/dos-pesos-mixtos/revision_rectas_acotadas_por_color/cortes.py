"""Revisión por perfiles aritméticos, sin instanciar las n filas."""
from collections import Counter
from itertools import product
from random import Random


def masa(h):
    return h*(h+1)//2


def tope(H, j):
    return masa(H)-masa(max(0, H-j))


def dividir(a, b):
    return (a+b-1)//b


def sacar(c, n, m, K):
    lim = m+8*K*K
    v = [sum(c[h:]) for h in range(1, K)]
    u = [x-1 for x in v if x > lim]
    num = n-1-sum(v)+sum(u)
    # Nivel común de truncación, con el sobrante quitado desde la derecha.
    lo, hi = lim, max([lim]+u)
    while lo < hi:
        z = (lo+hi)//2
        if sum(max(0, x-z) for x in u) > num:
            lo = z+1
        else:
            hi = z
    w = [min(x, lo) for x in u]
    if lo > lim:
        falta = num-sum(u)+sum(w)
        for i in reversed(range(len(w))):
            if w[i] == lo and falta:
                w[i] -= 1
                falta -= 1
        assert not falta
    w.extend([0]*(K-len(w)))
    b = [0]+[w[i]-w[i+1] for i in range(K-1)]
    assert min(b) >= 0 and sum(w)+w[0] <= (m-1)*(n-1-4*K)
    return b, sum(v)-sum(w), max([0]+[h for h in range(1, K) if c[h]])


def probar(K, n, m, l, datos):
    base = n*(n-1)//2
    assert sum(t*masa(h) for c in l for h, t in enumerate(c)) == base
    assert sum((h+1)*t for h, t in enumerate(l[1])) <= n*m
    p = 1024*K**4
    pocos = 16*K*K*m <= n
    g = []
    A = C = alto = 0
    for e, c in enumerate(l):
        if e and pocos:
            b, A, alto = sacar(c, n, m, K)
            if any(b):
                g.append((e, dict((h, t) for h, t in enumerate(b) if t)))
            continue
        H = max([0]+[h for h in range(1, K) if c[h] >= n]) if e else 0
        if H:
            g.append((e, {h:c[h] for h in range(1, H+1) if c[h]}))
        for h in range(H+1, K):
            if c[h] > p:
                g.append((e, {h:c[h]}))
            elif c[h]:
                if e:
                    A += h*c[h]
                    alto = h
                else:
                    C += h*c[h]
    assert A < n and 4*C < n
    S = sum(masa(h)*t for e, b in g for h, t in b.items())
    assert 2*S >= n*(n-1-4*K)
    ancho = [dividir((n-1)*sum((h+1)*t for h, t in b.items()), 2*S) for e, b in g]
    ix = [i for i, (e, b) in enumerate(g) if e]
    if pocos and ix:
        assert ancho[ix[0]] <= m-1
        ancho[ix[0]] = m-1
    error = sum(ancho[i] for i in ix)+(A > 0)-m
    if error > 0:
        assert not pocos and error <= 8*K
        ancho[ix[0]] -= error
    datos['pocos' if pocos else 'con ajuste' if error > 0 else 'sin ajuste'] += 1
    datos['con dos extremos'] += (A*C > 0)
    topes = [max(b) for e, b in g]
    for i, (e, b) in enumerate(g):
        if topes[i] > 1:
            assert sum(t for h, t in b.items() if h >= topes[i]-1) >= min(n-1, ancho[i]+3*K*K)
    for j in product(*(range(H+1) for H in topes)):
        t = sum(x*y for x, y in zip(ancho, j))
        datos['cortes'] += 1
        if t >= n-1-alto:
            continue
        ped = sum(tope(h, z)*v for (e, b), z in zip(g, j) for h, v in b.items())
        assert ped*n*(n-1) <= S*t*(2*n-1-t)


def generar():
    rand = Random(883913)
    datos = Counter()
    for K in range(2, 11):
        for caso in range(52):
            n = 16384*K**7+rand.randrange(0, caso+1)
            p = 1024*K**4
            M = [2, n//(16*K*K), n//(16*K*K)+1, n//4][caso % 4]
            l = [[0]*K for _ in range(2)]
            total = masa(n-1)
            margen = M*n
            for h in range(K-1, 1, -1):
                for e in range(2):
                    cap = min(total//masa(h), margen//(h+1) if e else total)
                    num = min(cap, rand.choice([0, 1, p, p+1, n-1, n, cap//3]))
                    if h < K-3:
                        num = min(num, p)
                    l[e][h] = num
                    total -= num*masa(h)
                    margen -= e*(h+1)*num
            l[1][1] = min(total, margen//2)
            l[0][1] = total-l[1][1]
            probar(K, n, M, l, datos)
    print(sorted(datos.items()))


if __name__ == '__main__':
    generar()
