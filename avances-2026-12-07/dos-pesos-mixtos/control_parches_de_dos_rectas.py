"""Control de parches por edades y reconstrucción de perfiles."""
from collections import Counter
from functools import cache
from itertools import combinations
from random import Random


def edades(ancho,marcas):
    tabla = {}
    limite = sum(ancho)+1
    for y in reversed(range(len(ancho))):
        for x in reversed(range(ancho[y])):
            valor = 0 if (x,y) in marcas else 1+min(
                tabla.get((x+1,y),limite),tabla.get((x,y+1),limite))
            assert valor<limite
            tabla[x,y] = valor
    return tabla


def perfil(l,n):
    P = Counter({j:l-1-j for j in range(1,l-1)})
    P[0] = n-1
    return P


def extra(l):
    return max(0,(l-2)**2-(l-1)**2//2)


@cache
def pieza(l,pareja):
    assert l>=3
    if pareja:
        X,Y = 2*((l-1)//2),2*(l//2)
        U = {(x,y) for x in range(1,X,2) for y in range(1,Y,2)
             if x==X-1 or y==Y-1}
        if l%2:
            U.add((0,0))
    elif l==3:
        X,Y,U = 2,1,{(1,0)}
    else:
        X = Y = l-2
        U = {(x,y) for x in range(X) for y in range(Y) if x+y>=X}
    T = edades([X]*Y,U)
    assert all(a<=1 for (x,y),a in T.items() if x==X-1 or y==Y-1)
    A = perfil(l,(l+1)//2)
    if pareja:
        A += A.copy()
    else:
        A[0] += extra(l)
    assert Counter(T.values())==A
    return X,Y,frozenset(U)


def coloca(W,R):
    assert W and list(W)==sorted(W,reverse=True) and W[-1]>0
    if not R:
        return []
    X = max(w for w,h in R)
    Y = max(h for w,h in R)
    area = sum(w*h for w,h in R)
    R = sorted(enumerate(R),key=lambda p:p[1][1])
    pos = [None]*len(R)
    y = 0
    while R:
        alto = R[-1][1][1]
        if y+alto>len(W):
            assert area>sum(W)-(Y-1)*W[0]-(X-1)*len(W)
            return None
        x = 0
        while R and x+R[-1][1][0]<=W[y+alto-1]:
            j,(w,h) = R.pop()
            pos[j] = (x,y)
            x += w
        y += alto
    return pos


def estantes():
    azar = Random(254)
    n = exitos = 0
    for _ in range(2000):
        H = azar.randrange(3,40)
        W = sorted((azar.randrange(1,41) for i in range(H)),reverse=True)
        R = [(azar.randrange(1,8),azar.randrange(1,7)) for i in range(azar.randrange(1,35))]
        X = max(w for w,h in R)
        Y = max(h for w,h in R)
        if sum(w*h for w,h in R)<=sum(W)-(Y-1)*W[0]-(X-1)*len(W):
            n += 1
        P = coloca(W,R)
        if P is None:
            continue
        exitos += 1
        vistas = set()
        for (w,h),(x,y) in zip(R,P):
            for r in range(y,y+h):
                for i in range(x,x+w):
                    assert 0<=r<len(W) and 0<=i<W[r] and (i,r) not in vistas
                    vistas.add((i,r))
    print("estantes",2000,"bajo la cota",n,"empaquetados",exitos)


def tablero(g,exteriores):
    D = sum(g)
    W = []
    x = D
    for a in g[:-1]:
        x -= a
        W += [x]*a
    N = Counter()
    A = Counter()
    Q = 0
    for (l,n),rep in exteriores.items():
        N[l] += rep
        Q += rep*((2*n-l)//2)
        for j,u in perfil(l,n).items():
            A[j] += rep*u
    L = []
    for l,n in N.items():
        if l>2:
            L += [pieza(l,True)]*(n//2)
            if n%2:
                L.append(pieza(l,False))
    X = max((w for w,h,U in L),default=1)
    Y = max((h for w,h,U in L),default=1)
    assert Q>=(Y-1)*W[0]+(X-1)*len(W)+sum(extra(l) for l,n in N.items() if n%2)
    P = coloca(W,[(w,h) for w,h,U in L])
    assert P is not None
    U = {(x,y) for y,w in enumerate(W) for x in range(w)}
    for (w,h,V),(x,y) in zip(L,P):
        for i in range(w):
            for j in range(h):
                if (i,j) not in V:
                    U.remove((x+i,y+j))
    T = edades(W,U)
    assert Counter(T.values())==A
    return T


def ejemplo(K,m,repartido):
    # Un doble por fila. La última clase es el punto distinguido.
    n = K-1
    a = {(i,j):1+int(j==(i%n if repartido else 0)) for i in range(m) for j in range(n)}
    D = sum(a.values())
    g = [sum(a[i,j] for i in range(m)) for j in range(n)]
    N = Counter({(K,n):m})
    incidencia = Counter({p:2 for p in a})
    for p,r in combinations(a,2):
        if p[0]!=r[0] and p[1]!=r[1]:
            N[a[p]+a[r],2] += 1
            incidencia[p] += 1
            incidencia[r] += 1
    T = tablero(g,N)
    for peso in (1,3,D+7):
        total = D+peso
        num = Counter({0:1})
        for (l,b),rep in N.items():
            num[total-l] -= rep
        for w in g:
            num[D-w] -= 1
        for p,w in a.items():
            num[total-w] += incidencia[p]-1
        num[D] += n-1
        num[total] -= sum(num.values())
        dif = Counter()
        for (x,y),e in T.items():
            dif[x+y] += 1
            dif[total-2-e] -= 1
        real = Counter()
        for j,q in dif.items():
            real[j] += q
            real[j+1] -= 2*q
            real[j+2] += q
        assert num==real
    return sum(1 for v in T.values() if not v)


if __name__=='__main__':
    assert __debug__
    for l in range(3,71):
        for par in (False,True):
            pieza(l,par)
    print("piezas",136)
    estantes()
    for m in (18,19):
        for repartido in (False,True):
            valores = [ejemplo(K,m,repartido) for K in range(5,15)]
            print("filas",m,"dobles repartidos",repartido,"marcas",*valores)
