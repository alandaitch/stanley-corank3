"""Construcción directa en tres ejes. Sin dependencias externas."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb


@cache
def capa(j):
    return frozenset((x,y,j-x-y) for x in range(j+1) for y in range(j+1-x))


@cache
def suma(t,i,n=1):
    return tuple(u+(n if k==i else 0) for k,u in enumerate(t))


@cache
def sombra(t):
    return frozenset(suma(t,i,-1) for i in range(3) if t[i])


def cubre(v,u):
    return v[0]>=u[0] and v[1]>=u[1] and v[2]>=u[2]


def maximos(d,C):
    return frozenset(v for v in capa(d) if all(not cubre(v,u) for u in C))


def serie(T):
    U = T
    H = Counter()
    while U:
        H[sum(next(iter(U)))] = len(U)
        U = frozenset().union(*(sombra(t) for t in U))
    return H


def polinomio(r,m,w=0):
    """Numerador por conteo de rectas e incidencias de todos los puntos."""
    D = sum(r)+m
    n = D+w
    pares = comb(D,2)-sum(comb(l,2) for l in r)
    C = Counter({0:1})
    for l in r:
        C[D-l] -= 1
    C[n-2] -= pares
    C[n-1] += 2*pares+sum(r)-D
    if w:
        C[D-1] -= m
        C[n-1] += m
        C[D] += 2+m
    C[n] -= sum(C.values())
    H = Counter()
    for j in range(n-2):
        H[j] = sum(c*comb(j+2-k,2) for k,c in C.items() if k<=j)
    return H


def paso(T,U,color,extra):
    nuevos = set(U)
    marca = {t:color(t) for t in T}
    for t,i in marca.items():
        nuevos.remove(suma(t,i))
    assert len(nuevos)==extra
    # Enumeración del cono de cada cara sobre la capa anterior completa.
    d = sum(next(iter(T)))
    for t,i in marca.items():
        j,k = (i+1)%3,(i+2)%3
        for a,b in product(range(t[j]+1),range(t[k]+1)):
            p = [0]*3
            p[i],p[j],p[k] = d-a-b,a,b
            u = tuple(p)
            if u in marca:
                assert marca[u]==i
            assert suma(u,i) not in nuevos


def prueba(r,m):
    D = sum(r)+m
    d = D-3
    r1,r2,r3 = r
    a,b,c,h = (r2,r3,r1+m-1,m-1) if m else (r2-1,r3-1,r1,1)
    A,B,H = (a+1,b,h),(0,b+1,c),(a,0,c+1)
    C = (A,B,H)
    assert all(sum(map(max,u,v))>=D for u,v in combinations(C,2))

    # Inicio uniforme desde una base.
    T = capa(0)
    for n in range(4,m+7):
        U = capa(n-3)
        paso(T,U,lambda v:0,n-2)
        T = U
    # Crecimiento de cada recta.
    for j in range(3):
        for l in range(3,r[j]+1):
            previo = r[:j]+(l,)+(2,)*(2-j)
            n = sum(previo)+m
            X = (a+1-r2+previo[1],b-r3+previo[2],h)
            Y = (0,b+1-r3+previo[2],c)
            U = maximos(n-3,(X,Y,H)[:j+1])
            regla = (lambda v:int(v[0]<X[0])) if j==0 else (lambda v:j-1)
            paso(T,U,regla,n-l)
            assert serie(U)==polinomio(previo,m)
            T = U
    assert T==maximos(d,C)

    def umbrales(t):
        x,y,z = t
        assert x+y+z < a+b+c
        if x>=a and y<b:
            return 0
        if y>=b and z<c:
            return 1
        if z>=c and x<a:
            return 2
        assert x<a and y<b and z<c
        return 0

    U = maximos(d+1,C)
    paso(T,U,umbrales,m+2)
    assert serie(U)==polinomio(r,m,1)
    # Los tres conflictos en el punto del ortante.
    q = (a,b,c)
    for j,i in enumerate([2,0,1]):
        v = suma(q,i,d-sum(q))
        assert v in T and cubre(suma(v,j),C[j])
    if m:
        for t in U:
            i = umbrales(t)
            assert all(umbrales(suma(t,j,-1))==i for j in range(3) if j!=i and t[j])
        for w in (2,4):
            V = frozenset(suma(t,umbrales(t),w-1) for t in U)
            assert serie(V)==polinomio(r,m,w)
    else:
        assert q in U
        assert all(any(cubre(suma(q,i),v) for v in C) for i in range(3))
        for w in (2,4):
            Hn = polinomio(r,m,w)
            assert all(Hn[j]==len(maximos(j,C)) for j in range(D))
    return len(T),len(U)


if __name__=='__main__':
    assert __debug__
    for m in range(5):
        casos = [prueba(r,m) for r in product(range(3,6),repeat=3)]
        print("Unitarios, casos, caras previas, caras posteriores",m,len(casos),
              sum(x for x,y in casos),sum(y for x,y in casos))
    for r,m in [((3,3,3),0),((3,3,3),1),((7,4,3),0),((3,5,7),6)]:
        print(r,m,prueba(r,m))
