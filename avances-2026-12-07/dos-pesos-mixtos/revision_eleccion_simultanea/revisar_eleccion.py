"""Pruebas de frontera contra las definiciones de ambos cierres."""
from functools import cache
from itertools import product, permutations
from random import Random


@cache
def e(v,i,h=1):
    u = list(v)
    u[i] += h
    return tuple(u)


@cache
def capa(n,L):
    return tuple(v for v in product(range(L+1),repeat=n) if sum(v)==L)


@cache
def bit(n,j):
    p = 1<<j
    return (((1<<(1<<n))-1)//((1<<(2*p))-1))*(((1<<p)-1)<<p)


def cierre(top,n,L):
    # Cierre simultáneo de todas las elecciones, un bit por elección.
    U = dict(top)
    for g in reversed(range(L)):
        for v in capa(n,g):
            valor = 0
            for i in range(n):
                valor |= U[e(v,i)]
            U[v] = valor
    return U


def palabra(n,L,w):
    # s se computa por posiciones relativas en la palabra, no por caras.
    rangos = [[] for _ in range(n)]
    for t,i in enumerate(w):
        rangos[i].append(t)
    def color(v):
        return max(range(n),key=lambda i:rangos[i][v[i]])
    s = {v:color(v) for l in range(L+1) for v in capa(n,l)}
    return s


def prepara(n,L,M,s):
    Y = sorted(v for v in s if not v[s[v]] or s[e(v,s[v],-1)]!=s[v])
    opc = [v for v in Y if sum(v)>=M]
    T = capa(n,L-1)
    variables = len(T)+len(opc)
    lleno = (1<<(1<<variables))-1
    G = cierre({v:bit(variables,j) for j,v in enumerate(T)},n,L-1)
    J = {v:lleno for v in Y}
    for j,v in enumerate(opc):
        J[v] = bit(variables,len(T)+j)
    for v,x in G.items():
        t = e(v,s[v])
        assert t not in J
        J[t] = x
    assert set(J)==set(s)
    return G,J,set(Y),lleno


def directo(n,L,s,G,J,lleno):
    T = {v:J[v] for v in capa(n,L)}
    C = cierre(T,n,L)
    T1 = {v:0 for v in capa(n,L+1)}
    for v in T:
        T1[e(v,s[v])] = T[v]
    C1 = cierre(T1,n,L+1)
    cero = (0,)*n
    debil = G[cero]
    fuerte = lleno
    for v in J:
        debil &= ~(J[v]^C[v])
        fuerte &= ~J[v]|C1[e(v,s[v])]
    return debil,debil&fuerte


def compresion(n,L,M,b,s,Y):
    if min(b)<0:
        return
    for r in range(n):
        for j in range(n):
            if j==r:
                continue
            k = next(k for k in range(n) if k not in (r,j))
            X = [v for v in s if v[r]==b[r] and all(x<=y for x,y in zip(v,b))
                 and sum(v)>=max(0,M-2)]
            # Se fijan las coordenadas adicionales en dimensión cuatro.
            for z in set(tuple(v[h] for h in range(n) if h not in (r,j,k)) for v in X):
                A = [v for v in X if tuple(v[h] for h in range(n) if h not in (r,j,k))==z]
                prev = None
                for l in sorted(set(map(sum,A))):
                    fila = sorted((v for v in A if sum(v)==l),key=lambda t:t[j])
                    corte = min((v[j] for v in fila if s[v]==j),default=fila[-1][j]+1)
                    assert all((v[j]>=corte)==(s[v]==j) for v in fila)
                    if prev is not None:
                        assert corte-prev in (0,1)
                    assert sum(v in Y and s[v]==j for v in fila)<=1
                    prev = corte


def transicion(n,L,M,w,s,G,J,Y,lleno):
    b = [-1]*n
    ultimo = [None]*n
    debil = fuerte = G[(0,)*n]
    comun = lleno
    for i in w:
        b[i] += 1
        cara = [v for v in s if v[i]==b[i] and all(x<=y for x,y in zip(v,b))]
        for v in cara:
            assert s[v]==i
            propia = v[i]>0 and all(x<=y for x,y in zip(e(v,i,-1),ultimo[i]))
            assert propia==(v not in Y)
            if propia:
                assert J[v]==G[e(v,i,-1)]
            grado = sum(v)
            for j,x in enumerate(v):
                if j!=i and x:
                    comun &= ~J[v]|J[e(v,j,-1)]
            if v[i] and not propia and grado>=M:
                u = e(v,i,-1)
                comun &= ~J[v]|J[u]
                j = s[u]
                assert j!=i
                otros = [k for k in range(n) if k not in (i,j)]
                if all(u[k]<b[k] for k in otros):
                    pago = J[v]
                    for k in otros:
                        q = e(u,k)
                        assert s[q]!=i and q[i]==b[i]-1
                        pago |= J[q]
                    debil &= ~J[u]|G[u]|pago
            if grado==L:
                continue
            faltan = False
            pago = 0
            for j in range(n):
                if j==i:
                    continue
                q = e(v,j)
                if v[j]==b[j]:
                    assert s[q]==j and q in Y
                    faltan = True
                else:
                    assert s[q]==i
                    pago |= J[q]
            if faltan and grado+1<M:
                comun &= J[v]
            comun &= ~G[v]|J[v]
            fuerte &= ~J[v]|G[v]|pago
            if not faltan:
                debil &= ~J[v]|G[v]|pago
        ultimo[i] = tuple(b)
        compresion(n,L,M,b,s,Y)
    return debil&comun,fuerte&comun


def ensayo(n,L,W):
    total = d = f = 0
    for w in W:
        s = palabra(n,L,w)
        for M in range(1,L+2):
            G,J,Y,lleno = prepara(n,L,M,s)
            A = directo(n,L,s,G,J,lleno)
            B = transicion(n,L,M,w,s,G,J,Y,lleno)
            assert A==B
            total += G[(0,)*n].bit_count()
            d += A[0].bit_count()
            f += A[1].bit_count()
    print("ejes",n,"grado",L,"palabras",len(W),"conjuntos",total,"debil",d,"fuerte",f)


if __name__=='__main__':
    assert __debug__
    ensayo(3,1,set(permutations((0,0,1,1,2,2))))
    azar = Random(284)
    for n,L in ((3,2),(3,3),(4,2)):
        W = [tuple(azar.sample(list(range(n))*(L+1),n*(L+1))) for _ in range(60)]
        ensayo(n,L,W)
