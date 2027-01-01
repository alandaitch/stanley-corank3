"""STMCX. Python 3.10 o posterior, con aserciones y -B."""
from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import accumulate, combinations
import json
from random import Random
import sys
from mosaicos_de_rombos import malla, trasladar
from asignar_tres_rayos import verificar


def datos(s):
    h = 8*s
    m = 6*h+1
    assert s > 0
    X = [0]
    for i in range(1, m):
        j = min(i, m-i)
        t = (6, 3, -2, 5) if j <= 2*h else (2, 2, -5, 1)
        X.append(t[j % 4])
    A = [3, 8, 0, 4, 12, 4, 7, 8, 1, 6, 12, 6]
    B = [0, 3, -2, 0, 6, 5]
    C = [5, -2, -2, 7, 1, 4]
    lista = A + ([4]+A[1:])*(s-1) + B*s + (C[:-1]+[3])*(s-1) + C
    assert Counter(lista) == Counter(X[i]+X[2*i] for i in range(1, 3*h+1))
    return X, lista


def lados(s):
    X, lista = datos(s)
    m = len(X)
    libres = set(range(1, m))
    cubetas = defaultdict(list)
    for x in range(1, m):
        if x not in libres:
            continue
        i = x
        while True:
            j = 2*i % m
            libres.remove(i)
            libres.remove(m-i)
            cubetas[X[i]+X[j]].append((i, m-j))
            i = j
            if i == x:
                break
    P = [cubetas[u].pop() for u in lista]
    Q = [(m-i, m-j) for i, j in P]
    return P, Q


def intervalos(W, signo):
    h = (len(W)-1)//6
    t = W[0]
    for r in range(1, 2*h+1):
        a, b, c = (W[signo*i] for i in (2*r-1, 2*r, -r))
        t += a
        yield t, t+c
        if r < 2*h:
            yield t+b, t+b+c
        t += b+c
    assert t == sum(W)


def cortes(W, pares):
    return list(accumulate((W[i]+W[j] for i, j in pares), initial=W[0]))[:-1]


def margen(W, P, Q):
    res = []
    for p, sig in ((P, 1), (Q, -1)):
        c = cortes(W, p)
        for i, (a, b) in enumerate(intervalos(W, sig)):
            k = 3*(i//4)+(1, 1, 2, 3)[i % 4]
            res.append(min(c[k]-a, b-c[k]))
    return min(res)


def contiene(c, a, b):
    t = bisect_left(c, a)
    return t < len(c) and c[t] <= b


def construir(W, P, Q, wp, wq):
    m = len(W)
    assert m % 6 == 1 and all(type(i) == int and i > 0 for i in W+[wp, wq])
    N = sum(W)
    T = malla(m)
    _, V = trasladar(T, W)
    R = {x for x in V.values() if min(x)}
    lineas = [(i, j, k) for i, j in combinations(range(m), 2)
              if j < (k := (-i-j) % m)]
    for eje, (pares, sig, d) in enumerate(((P, 1, wp), (Q, -1, wq))):
        assert sorted(x for par in pares for x in par) == list(range(1, m))
        c = cortes(W, pares)
        I = set(intervalos(W, sig))
        assert all(contiene(c, a, b) for a, b in I)
        assert I == {(v[1-eje], sum(W)-v[2]) for x, v in V.items()
                     if min(x) and x[eje] == 1}
        if eje:
            c = [t+wp for t in c]
        assert all(contiene(c, v[1-eje], N-v[2]) for v in R)
        R = {(x+d, y, z) if not eje else (x, y+d, z) for x, y, z in R}
        R.update((d, t, N-t) if not eje else (t, d, N-t) for t in c)
        lineas.extend((i, j, m+eje) for i, j in pares)
        N += d
    lineas.append((0, m, m+1))
    assert len(lineas)*6 == (m+2)*(m+1)
    return verificar(W+[wp, wq], lineas, R)


def ejemplo():
    W = [1, 126, 93, 143, 150, 132, 87, 149, 154, 128, 90, 146, 156, 127, 89,
         147, 152, 124, 64, 115, 123, 119, 67, 114, 122, 125, 113, 66, 118,
         120, 112, 65, 121, 155, 145, 91, 129, 153, 142, 92, 131, 157, 148,
         86, 133, 151, 144, 88, 130]
    P, Q = lados(1)
    assert len(set(W+[2, 3])) == 51 and margen(W, P, Q) >= 1
    return construir(W, P, Q, 2, 3)


def ensayos():
    for s in range(1, 121):
        X, D = datos(s)
        W = [12+x for x in X]
        C = list(accumulate((24+u for u in D), initial=W[0]))
        for i, (a, b) in enumerate(intervalos(W, 1)):
            t = C[3*(i//4)+(1, 1, 2, 3)[i % 4]]
            assert a < t < b
    print('Tablas de masas para s de 1 a 120.')
    rng = Random(112)
    for s in (1, 50):
        P, Q = lados(s)
        X, _ = datos(s)
        m = len(X)
        for _ in range(25):
            W = [rng.randrange(1, m)]
            W.extend((12+x)*m*m+rng.randrange(1-m, m) for x in X[1:])
            assert margen(W, P, Q) > 0
        print('Módulo', m, 'con 25 perturbaciones.')
    for s in (1, 2, 3):
        X, _ = datos(s)
        m = len(X)
        # En el caso unitario basta que las órbitas de -2 sean pares.
        P, Q = [], []
        cubiertos = set()
        for x in range(1, m):
            if x in cubiertos:
                continue
            y = x
            while y not in cubiertos:
                cubiertos.add(y)
                z = -2*y % m
                (Q if len(P) > len(Q) else P).append((y, z))
                y = z
            if len(P) != len(Q):
                break
        if len(P) == len(Q):
            z = construir([1]*m, P, Q, 1, 1)
            print('Unitario', m+2, 'puntos,', len(z['maximales']), 'maximales.')
    X, _ = datos(1)
    z = construir([12+x for x in X], *lados(1), 7, 39)
    print('Pesos centrales', len(z['maximales']), 'maximales.')
    z = ejemplo()
    print('Ejemplo', len(set(z['pesos'])), 'pesos distintos, masa', sum(z['pesos']),
          'ternas', len(z['largas']), 'maximales', len(z['maximales']),
          'divisores', sum(z['h']))


if __name__ == '__main__':
    if sys.argv[1:] == ['--ejemplo']:
        print(json.dumps(ejemplo(), separators=(',', ':')))
    else:
        ensayos()
