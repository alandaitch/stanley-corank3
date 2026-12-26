"""Iniciales de dos puntos externos en característica cero, por eliminación exacta."""
from math import gcd
from itertools import accumulate


def val(a):
    assert a
    v = 0
    while a%3==0:
        a //= 3
        v += 1
    return v


def iniciales(filas,valuado):
    # Las filas son diccionarios de monomios de grado fijo sobre los enteros.
    # Solo se usan combinaciones lineales invertibles sobre los racionales.
    def prioridad(mon,a):
        i,j,k = mon
        if valuado:
            return 10000*val(a)+j+101*k
        return (-i,-j,-k)
    base = {}
    for f in filas:
        for p,h in base.items():
            if p not in f:
                continue
            r = {x:f.get(x,0)*h[p]-h.get(x,0)*f[p] for x in f.keys()|h.keys()}
            g = gcd(*r.values())
            f = {x:a//g for x,a in r.items() if a}
        if f:
            p = min(f,key=lambda x:prioridad(x,f[x]))
            assert p not in base
            base[p] = f
    return set(base)


def sin_un_grupo(clases):
    P = []
    for i in range(len(clases)):
        g = [1]
        for j,L in enumerate(clases):
            if j!=i:
                for b in L:
                    g = [x+y*b for x,y in zip(g+[0],[0]+g)]
        P.append(g)
    return P


def mult(G,d):
    # Coeficientes de z^(d-j) y^j de cada múltiplo monomial de grado d.
    for h in G:
        for i in range(d-len(h)+2):
            yield {i+j:u for j,u in enumerate(h) if u}


def revisa(grados,coinciden,valuado):
    n = sum(grados)
    assert max(grados)<2*min(grados)
    if valuado:
        assert grados[0]+grados[1]<3*grados[-1] and n*101<10000
    # Y=x. Si coinciden, Z=x+m y. Si difieren, Z=y.
    m = 3 if valuado else 1
    a = [0]+list(accumulate(grados))
    clases = [range(i+1,j+1) for i,j in zip(a,a[1:])]
    if valuado:
        clases = [[i]*g for i,g in enumerate(grados,1)]
    # Formas z+b y+c x. Las pendientes de clases diferentes son distintas.
    b = lambda k:10*k+1
    c = lambda k:2*k+k%2
    B = [[b(k) for k in L] for L in clases]
    C = [[c(k) if not coinciden else b(k)-m*c(k) for k in L] for L in clases]
    for R in (B,C):
        assert sum(len(set(L)) for L in R)==len(set(sum(R,[])))
    P,Q = sin_un_grupo(B),sin_un_grupo(C)
    estandar = {(0,0,0)}
    diferencias = 0
    for d in range(1,n):
        e = d-1
        # Normalizamos primero módulo YZ. Los términos normales son z^d
        # y dos familias de d términos cada una.
        eje = (0,0,d)
        X = [(1,i,e-i) if coinciden else (1+i,0,e-i) for i in range(d)]
        Y = [(0,1+i,e-i) for i in range(d)]
        filas = []
        for h in mult(Q,e):
            # Y externo por un polinomio módulo Z.
            filas.append({X[i]:u for i,u in h.items()})
        for h in mult(P,e):
            # Z por un polinomio módulo Y.
            F = {Y[i]:u*(m if coinciden else 1) for i,u in h.items()}
            if coinciden:
                F.update({X[i]:u for i,u in h.items()})
            filas.append(F)
        J = iniciales(filas,valuado)
        I = iniciales(({Y[i]:u for i,u in h.items()} for h in mult(P,e)),valuado)
        A = {i for i,x in enumerate(X) if x not in J}
        U = {i for i,y in enumerate(Y) if y not in I}
        B0 = {i for i,y in enumerate(Y) if y not in J}
        H = d-sum(max(0,d-n+g) for g in grados)
        assert len(U)==H and len(A)+len(B0)==2*H
        if coinciden:
            assert A<=U<=B0
            diferencias += len(B0-A)
        else:
            assert U==B0
        estandar.update(({eje}|set(X)|set(Y))-J)
    maximos = set(estandar)
    for x in estandar:
        for i in range(3):
            if x[i]:
                u = list(x)
                u[i] -= 1
                assert tuple(u) in estandar
                maximos.discard(tuple(u))
    bajos = [x for x in maximos if sum(x)<n-1]
    assert bajos and len(maximos)-len(bajos)==2*len(grados)-1
    print("grados",*grados,"3-adica",valuado,"coinciden",coinciden,
          "diferencia",diferencias,"maximos bajos",len(bajos),"ejemplo",min(bajos))


def fusiones():
    # Control combinatorio de la última implicación con longitudes de tres a siete partes.
    casos = 0
    from itertools import permutations
    for r in range(3,8):
        P = tuple(range(r,2*r))
        for L in permutations(P):
            for m in range(1<<(r-1)):
                cortes = [0]+[x for i,x in enumerate(accumulate(L)) if i==r-1 or m>>i&1]
                partes = [b-a for a,b in zip(cortes,cortes[1:])]
                assert (max(partes)<=max(P))==(len(partes)==r)
                casos += 1
    print("agrupaciones",casos)


if __name__=='__main__':
    assert __debug__
    for C in (False,True):
        revisa([7,6,5,4],C,False)
        revisa([12,11,10,9,8],C,True)
    fusiones()
