"""Control auxiliar de Edades sin cota. Python 3 con aserciones."""
from collections import Counter
from itertools import combinations, product
from random import Random


def filas(l):
    yield [0]*(2*l-1)
    for t in range(1, l):
        yield ([t]*(l-t+1)+list(range(t-1, 0, -1))+[0]*(l-t)
               +list(range(1, t)))
    for u in range(l-1):
        yield ([u]+list(range(l-1, u+1, -1))+[u+1]*(u+2)
               +list(range(u+2, l))+[u]*u)
    yield [l-1]+[0]*(l-1)+[l-1]*(l-1)


def patron(l):
    X = list(filas(l))
    assert len(X) == 2*l
    C = Counter()
    for t, row in enumerate(X):
        ant = X[t-1]
        assert len(row) == 2*l-1
        for i, v in enumerate(row):
            assert 0 <= v < l
            assert v == 0 or v == 1+min(ant[i], ant[(i+1) % len(row)])
        C.update(row)
    V = [C[j] for j in range(l)]
    assert V == [l*(l+1)//2+2*l-1]+[3*l+j-1 for j in range(1, l)]
    return V


def mezclar(U, v):
    l = len(U)
    B = max(map(abs, v))
    w = [2*B*t for t in U]
    for i in range(1, l-1):
        c = v[i]-v[i+1]+2*B
        assert c >= 0
        for j in range(i+1):
            w[j] += c
    c = v[0]-v[1]-w[0]+w[1]
    if c >= 0:
        w[0] += c
    else:
        w = [x-(1+(j > 0))*c for j, x in enumerate(w)]
    e = v[-1]+10*l*l*B-w[-1]
    assert e >= 0 and all(w[j]+e == v[j]+10*l*l*B for j in range(l))


def rect(a, b):
    C = Counter(i+j for i in range(a) for j in range(b))
    l = a+b-1
    for j in range(1, l+2):
        d = (j+1)*C[j-1]-j*C[j]
        assert 0 <= d <= 2*l*l and (d > 0) == (a <= j <= l)
    L = C+Counter(i for k in range(1, a) for i in range(k))
    assert L == Counter(i for k in range(b, a+b) for i in range(k))


def simular(h, marcas):
    edad = {}
    for x in reversed(range(len(h))):
        for y in reversed(range(h[x])):
            edad[x, y] = (0 if (x, y) in marcas else
                          1+min(edad.get((x+1, y), 10**6),
                                edad.get((x, y+1), 10**6)))
    return edad


def franja(s, rng):
    n = rng.randrange(9*s, 14*s)
    cortes = [0]+sorted(rng.sample(range(1, n), 2))+[n]
    h = sorted([rng.randint(6*s, n) for _ in range(n)], reverse=True)
    j = rng.randrange(1, s)
    U = list(filas(s))
    marcas, lejos = set(), set()
    orig = {}
    for f, (a, b) in enumerate(zip(cortes, cortes[1:])):
        for x in range(a, b):
            for y in range(h[x]):
                if f == 0:
                    d = U[(-x-y) % (2*s)][x % (2*s-1)]
                elif f == 1:
                    d = max(0, j-(x-a) % s-y % s)
                    if d == j and (x-a)//s % 2:
                        d = 0
                else:
                    d = min((x-y) % (2*s-1), (y-x) % (2*s-1))
                orig[x, y] = d
                z = min([b-x]+[i-x+h[i]-y for i in range(x, min(b, x+2*s+1))
                                if h[i] >= y]+[i-x for i in range(x, min(b, x+2*s+1))
                                               if h[i] < y])
                if not d or z <= s:
                    marcas.add((x, y))
                if z > 2*s:
                    lejos.add((x, y))
    edad = simular(h, marcas)
    assert max(edad.values()) < s
    assert all(edad[u] == orig[u] for u in lejos)
    a, b = cortes[1:3]
    cambiar = {(x, y) for x in range(a, b, s) for y in range(0, h[x], s)
               if (x, y) in lejos}
    nueva = simular(h, marcas ^ cambiar)
    assert all(nueva[u] == (j-edad[u] if u in cambiar else edad[u]) for u in edad)
    return len(edad), len(cambiar)


def geometria(a, largas):
    m = len(a)
    n = sum(a)
    r = n-3
    lineas = list(largas)
    for i, j in combinations(range(m), 2):
        if not any(i in L and j in L for L in largas):
            lineas.append((i, j))
    from math import comb
    H = [0]*(r+1)
    for bits in range(1 << n):
        soporte = {i for i in range(m)
                   if (bits >> sum(a[:i])) & ((1 << a[i])-1)}
        if any(soporte.issubset(L) for L in lineas):
            continue
        d = n-bits.bit_count()
        for i in range(d, r+1):
            H[i] += (-1)**(i-d)*comb(r-d, i-d)
    w = [sum(a[i] for i in L) for L in lineas]
    casos = 0
    for s in range(2, r+2):
        if max(H[r-s] if r >= s else 0, H[r-s+2]) > H[r-s+1]:
            continue
        q = [H[r]]+[H[r-j]-H[r-j+1] for j in range(1, s)]
        V = [0]*s
        p = a.index(max(a))
        for L, W in zip(lineas, w):
            if (p in L if a[p] > s else W > s+1):
                continue
            assert W <= s+1
            for j in range(s):
                V[j] += max(0, W-j-1)-sum(max(0, a[i]-j-1) for i in L)
        assert max(abs(x-y) for x, y in zip(q, V)) <= (0 if a[p] > s else 4*s*n)
        casos += 1
    return casos


if __name__ == '__main__':
    rng = Random(3001226)
    periodos = mezclas = rects = 0
    for l in range(2, 129):
        U = patron(l)
        periodos += sum(U)
        for _ in range(30):
            mezclar(U, [rng.randint(-1000, 1000) for i in range(l)])
            mezclas += 1
        for a in range(1, (l+1)//2+1):
            rect(a, l+1-a)
            rects += 1
    print("Edades hasta 127, celdas de períodos", periodos)
    print("Mezclas", mezclas, "rectángulos", rects)
    pruebas = [franja(s, rng) for s in range(2, 17) for _ in range(5)]
    print("Tableros", len(pruebas), "celdas y cambios", tuple(map(sum, zip(*pruebas))))
    datos = [geometria(a, L) for a in product(range(1, 5), repeat=4)
             if sum(a) <= 10 for L in ([], [(0, 1, 2)])]
    print("Expansiones", len(datos), "pares con máximo", sum(datos))
