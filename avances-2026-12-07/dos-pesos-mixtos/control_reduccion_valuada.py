"""Control de iniciales puras por espacios de múltiplos homogéneos."""
from collections import Counter
from itertools import combinations, product
from math import gcd
from random import Random


def multiplicar(f, g):
    h = [0]*(len(f)+len(g)-1)
    for i, x in enumerate(f):
        if x:
            for j, y in enumerate(g):
                h[i+j] += x*y
    return h


def primitivo(f):
    d = gcd(*f)
    return [x//d for x in f] if d else f


def cubren(f, g):
    # Coprimalidad en Q[x,z]. Los coeficientes van de z puro a x puro.
    if not f[-1] and not g[-1]:
        return False
    p, q = f[:], g[:]
    while p and not p[-1]:
        p.pop()
    while q and not q[-1]:
        q.pop()
    while q:
        while len(p) >= len(q):
            u, v = p[-1], q[-1]
            p = [v*a for a in p[:-len(q)]] + [
                v*a-u*b for a,b in zip(p[-len(q):], q)]
            while p and not p[-1]:
                p.pop()
            p = primitivo(p)
        p, q = q, p
    return len(p) == 1


def lider(f, regla):
    # Regla de menor prioridad numérica. Se usan 3v_2 y un peso relativo.
    w, desempate = regla
    return min((j for j,x in enumerate(f) if x),
               key=lambda j: (3*((f[j] & -f[j]).bit_length()-1)+w*j,
                              desempate*j))


def inicial(F, regla):
    g = [len(f)-1 for f in F]
    n = sum(g)
    if len(F) == 1:
        return [g[0]]
    H = []
    for i in range(len(F)):
        p = [1]
        for j, f in enumerate(F):
            if i != j:
                p = multiplicar(p,f)
        H.append(p)
    # El grado d se representa por las posiciones 0,...,d de x.
    anterior, esquinas = set(), []
    for d in range(n-g[0], n):
        base = {}
        for p, b in zip(H,g):
            t = d+b-n
            for k in range(t+1):
                fila = [0]*k+p+[0]*(t-k)
                for i, otra in base.items():
                    if fila[i]:
                        a, b0 = otra[i], fila[i]
                        fila = primitivo([a*x-b0*y for x,y in zip(fila,otra)])
                        assert any(fila)
                i = lider(fila,regla)
                assert i not in base
                base[i] = fila
        hereda = anterior | {i+1 for i in anterior}
        assert hereda <= base.keys()
        anterior = set(base)
        esquinas.extend((j,d-j) for j in anterior-hereda)
    assert anterior == set(range(n))
    esquinas.sort()
    assert esquinas[0][0] == 0 and esquinas[-1][1] == 0
    if any(y+u != n for (x,y),(u,v) in zip(esquinas,esquinas[1:])):
        return None
    cortes = [x for x,y in esquinas]+[n]
    anchos = [b-a for a,b in zip(cortes,cortes[1:])]
    assert sorted(anchos,reverse=True) == g
    return anchos


def construir(d):
    # Devuelve None en la primera violación de la regla.
    F = []
    for a in reversed(d):
        t = [1]
        for f in F:
            if len(t) == a+1:
                break
            t = multiplicar(t,f)
            if len(t) > a+1:
                return None
        t = [0]*(a+1-len(t))+t
        if F:
            t[0] += 1
        F.insert(0,t)
    return [[x << (len(f)-j-1) for j,x in enumerate(f)] for f in F]


def particiones(g):
    for signos in product([0,1],repeat=len(g)-1):
        X, Z = ([b for b,i in zip(g[1:],signos) if i==j] for j in (0,1))
        for e in range(g[0]+1):
            h = g[0]-e
            A = construir(([e] if e else [])+X)
            B = construir(([h] if h else [])+Z)
            if A is None or B is None:
                continue
            B = [p[::-1] for p in B]
            f1 = multiplicar(A.pop(0) if e else [1],B.pop(0) if h else [1])
            F = [f1]+[(A,B)[i].pop(0) for i in signos]
            yield e, X, Z, F


def admisible(lista):
    for i,u in enumerate(lista):
        prefijos = {sum(lista[i+1:j]) for j in range(i+2,len(lista)+1)}
        if u < sum(lista[i+1:]) and u not in prefijos:
            return False
    return True


def verificar(F, regla, exigir=None):
    anchos = inicial(F,regla)
    if exigir is not None:
        assert exigir == anchos
    if anchos is None:
        return False
    g = [len(f)-1 for f in F]
    p = [lider(f,regla) for f in F]
    assert all(u == 0 or u == b for u,b in zip(p[1:],g[1:]))
    for lado in [True,False]:
        H = [f for f,u in zip(F[1:],p[1:]) if bool(u)==lado]
        d = [len(f)-1 for f in H]
        e = p[0] if lado else g[0]-p[0]
        assert admisible(([e] if e else [])+d)
        for i,j in combinations(range(len(H)+1),2):
            assert inicial(H[i:j],regla) == (d[i:j][::-1] if lado else d[i:j])
    return True


def principal():
    regla = (0,-1)
    cuenta = Counter()
    for r in range(2,6):
        for g in combinations(range(1,8),r):
            g = list(reversed(g))
            for e,X,Z,F in particiones(g):
                assert all(cubren(f,u) for f,u in combinations(F,2))
                assert lider(F[0],regla) == e
                verificar(F,regla,X[::-1]+[g[0]]+Z)
                cuenta[r]+=1
    print("Construcciones por cantidad de factores",dict(cuenta))
    g = [24,13,12,11,7,4,3]
    for e,X,Z,F in particiones(g):
        assert 0 < e < g[0]
        assert all(cubren(f,u) for f,u in combinations(F,2))
        verificar(F,regla,X[::-1]+[g[0]]+Z)
        print("Separación",e,X,Z)
    assert any(e==13 for e,X,Z,F in particiones(g))
    # Ejemplos sin imponer la construcción ni la partición.
    azar = Random(253)
    cuenta = Counter()
    for r in range(2,6):
        for _ in range(80):
            g = sorted(azar.sample(range(1,9),r),reverse=True)
            F = []
            for b in g:
                while True:
                    f = [azar.choice([1,-1]) << azar.randrange(7) for _ in range(b+1)]
                    if all(cubren(f,u) for u in F):
                        F.append(f)
                        break
            for orden in product([-2,0,2],[-1,1]):
                cuenta[(r,verificar(F,orden))]+=1
    print("Formas adicionales por cantidad y pureza",dict(sorted(cuenta.items())))


if __name__ == '__main__':
    assert __debug__
    principal()
