"""Control auxiliar de la síntesis. Python 3.12, sin bibliotecas externas."""
from math import comb
from itertools import combinations, product, chain
from collections import Counter

def lineas(m, largas=()):
    lista = [frozenset(f) for f in largas]
    for i, j in combinations(range(m), 2):
        k = sum(i in L and j in L for L in lista)
        assert k <= 1
        if not k:
            lista.append(frozenset((i, j)))
    return lista

def producto(f, g):
    out = [0]*(len(f)+len(g)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i+j] += a*b
    return out

def generadores(a, rectas):
    n = sum(a)
    h = [0]*(n-2)
    # Por soporte, con multiplicidades binomiales positivas en cada punto.
    gen = [0]*(n+1)
    for k in range(3, len(a)+1):
        for S in combinations(range(len(a)), k):
            if any(set(S) <= R for R in rectas):
                continue
            f = [1]
            for i in S:
                f = producto(f, [0]+[comb(a[i], j) for j in range(1, a[i]+1)])
            for j, v in enumerate(f):
                gen[j] += v
    for j in range(3, n+1):
        for z in range(j-2):
            h[n-j+z] += gen[j]*comb(j-3, z)*(-1)**z
    return h

def delta(a, rectas, z):
    n = sum(a)
    return (n-z-sum(max(0, sum(a[i] for i in L)-z) for L in rectas)
            +sum((sum(i in L for L in rectas)-1)*max(0, w-z)
                 for i, w in enumerate(a)))

def verificar(a, R):
    h = generadores(a, R)
    n = sum(a)
    assert h[0] == 1 and min(h) > 0
    for i in range(len(h)):
        assert h[i]-(h[i-1] if i else 0) == delta(a, R, n-i-1)
    desc = sum(x > y for x, y in zip(h, h[1:]))
    assert (desc <= 2) == (n < 5 or delta(a, R, 4) >= 0)
    if max(a) >= 4:
        for p, w in enumerate(a):
            if w >= 4:
                acotadas = all(sum(a[i] for i in L) <= 4 for L in R if p not in L)
                assert (desc <= 2) == acotadas
    return h, desc

def familia():
    fano = [tuple((j+t) % 7 for t in (0, 1, 3)) for j in range(7)]
    for m, L in [(3, []), (4, []), (5, [(0, 1, 2)]), (6, [(1, 2, 3, 4)]), (7, fano)]:
        R = lineas(m, L)
        v = Counter()
        for a in product(range(1, 5 if m <= 5 else 4), repeat=m):
            if tuple(sorted(a)) != a and m >= 6:
                continue
            h, caidas = verificar(a, R)
            v[min(caidas, 3)] += 1
            for d in (2, 3):
                H = producto([1]*d, producto([1]*d, [1]*d))
                h2 = producto(H, list(chain.from_iterable([t]+[0]*(d-1) for t in h))[:d*(len(h)-1)+1])
                a2 = [d*x for x in a]
                assert all(y-(h2[i-1] if i else 0) == delta(a2, R, sum(a2)-i-1)
                           for i, y in enumerate(h2))
                if sum(a) >= 5:
                    i = sum(a2)-4*d-1
                    assert (h2[i] >= (h2[i-1] if i else 0)) == (caidas <= 2)
        print('Puntos', m, 'rectas', len(R), 'cero, una, dos o más de dos caídas', *(v[z] for z in range(4)))

def escalera(a):
    n = sum(a)
    cortes = [sum(a[:i]) for i in range(1, len(a))]
    return {(x, y) for b in cortes for x in range(b) for y in range(n-b)}

def ideal(a):
    cortes = [sum(a[:i]) for i in range(1, len(a))]
    return {(x, y, z) for b, c in combinations(cortes, 2)
            for x in range(b) for y in range(c-b) for z in range(sum(a)-c)}

def ejemplos():
    c = terminos = 0
    for m in range(4, 8):
        R = lineas(m)
        exteriores = [2]*(m-1)
        G = ideal(exteriores)
        for d in (1, 2, 3, 5):
            dilatado = {tuple(d*x+y for x, y in zip(v, e))
                        for v in G for e in product(range(d), repeat=3)}
            a = [d*x for x in exteriores]
            E = escalera(a)
            assert all((x, y) in E for x, y, z in dilatado)
            for w in (1, 3, 4*d+1):
                I = {(x, y, z+w) for x, y, z in dilatado}
                I.update((x, y, z) for x, y in E for z in range(w))
                h, caidas = verificar(a+[w], R)
                if w == 4*d+1:
                    assert caidas >= 4*d-2
                grados = Counter(map(sum, I))
                assert [grados[i] for i in range(len(h))] == h and max(grados) == len(h)-1
                for x, y, z in I:
                    if x:
                        assert (x-1, y, z) in I
                    if y:
                        assert (x, y-1, z) in I
                    if z:
                        assert (x, y, z-1) in I
                    if x+y+z < len(h)-1:
                        assert any(p in I for p in ((x+1,y,z),(x,y+1,z),(x,y,z+1)))
                c += 1
                terminos += len(h)
    print('Dilataciones con un centro libre', c, 'coeficientes', terminos)

familia()
ejemplos()
