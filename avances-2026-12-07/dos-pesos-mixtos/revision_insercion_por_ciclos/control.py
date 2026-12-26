"""Verificación independiente de circuitos de ciclos y de inserciones."""
from collections import Counter
from functools import reduce
from itertools import combinations, product
from operator import xor


def perfil(n, sitios):
    dominio = set()
    for v in sitios:
        dominio.update(product(*(range(h) for h in v)))
    P = Counter({n:1,0:-len(sitios)})
    for b in dominio:
        for e,z in enumerate((1,-3,3,-1)):
            P[n-3-sum(b)+e] += z
    return P, dominio


def rango(lista):
    base = {}
    for x in lista:
        while x and x.bit_length() in base:
            x ^= base[x.bit_length()]
        if x:
            base[x.bit_length()] = x
    return len(base)


def menor(lista):
    return tuple(map(min,zip(*lista)))


def opciones(sitios, interior, podar=False):
    n = sum(sitios[0])
    marcas = [tuple(0 if k==j else x for k,x in enumerate(v))
              for v in sitios for j in range(3)]
    if interior:
        marcas.append(menor(sitios))
    E = len(marcas)-int(podar)
    ciclos = {}
    for x in range(1,1<<len(marcas)):
        if (not podar or not x&1) and (x&7).bit_count()%2 == (x>>6) and (x&56).bit_count()%2 == (x>>6):
            ciclos[x] = menor([b for i,b in enumerate(marcas) if x>>i&1])
    d = [n-sum(b) for b in marcas]
    assert min(d) > 0
    if podar:
        d[0] = 0
    P, conjunto = perfil(n,sitios)
    todos = exactos = no_simples = 0
    primero = None
    for base in combinations(ciclos,E-2):
        extra = reduce(xor,base)
        if extra <= base[-1] or rango(base) < E-2:
            continue
        C = base+(extra,)
        todos += 1
        M = [n-sum(ciclos[x]) for x in C]
        assert sum(M) >= n+sum(d)
        if sum(M) > n+sum(d):
            continue
        exactos += 1
        primero = (C,M,d,P)
        if any((x&63).bit_count()>2 for x in C):
            no_simples += 1
        assert sitios[0] != sitios[1]
        esperado = Counter(M)
        esperado.subtract(w for w in d if w)
        assert esperado == P
        assert all(b not in conjunto for b in marcas[int(podar):])
        for a in product(range(n), repeat=3):
            falta = any(all(i<=j for i,j in zip(ciclos[x],a)) for x in C)
            assert falta == (a not in conjunto)
    # Con todas las salidas y dos sitios, los filtros positivos son conexos
    # exactamente si se suministra la arista interna.
    assert bool(exactos) == (interior and not any(b in conjunto for b in marcas[int(podar):]))
    print('sitios',sitios,'interior',interior,'poda',podar,'circuitos',todos,
          'exactos',exactos,'algún ciclo no simple',no_simples)
    return primero


def colores(sitios, datos):
    C,M,d,P = datos
    n = sum(sitios[0])
    total = validos = triples = 0
    for B in product(*[[x for x in range(1,8) if i==6 or not (x>>(i%3))&1]
                       if d[i] else [0] for i in range(7)]):
        A = [B[i]|B[i+1]|B[i+2]|B[6] for i in (0,3)]
        if any((A[i]&~(1<<j))&~(B[3*i+j]|(B[6] if i==j and (i==0 or d[0]) else 0))
               for i in range(2) for j in range(3)):
            continue
        if any(A[i].bit_count()==1 and not all(B[3*i+j]&A[i] or (i==j and (i==0 or d[0]) and B[6]&A[i]) for j in range(3)) for i in range(2)):
            continue
        L = sum(x.bit_count()-1 for x in A)
        D = sum(x.bit_count()-1 for x in B if x)
        k = L+1-D
        if not 0<=k<=len(C):
            continue
        for activos in combinations(range(len(C)),k):
            inactivos = [i for i in range(len(C)) if i not in activos]
            posibles = [[j for j in range(3)
                        if all(B[e]>>j&1 for e in range(7) if C[i]>>e&1)]
                        for i in inactivos]
            for elegidos in product(*posibles):
                total += 1
                if any(not reduce(xor,(1<<j for i,j in zip(inactivos,elegidos) if C[i]>>e&1),0)
                       for e in range(7) if B[e].bit_count()>1 and not any(C[i]>>e&1 for i in activos)):
                    continue
                validos += 1
                triples += 7 in B
                assert 7 not in B
                if d[0]:
                    assert not (A[0]&2 and A[1]&1)
                elif A[0].bit_count()>=2:
                    assert not A[1]&1
                G = [M[i] for i in activos]+[d[e] for e,x in enumerate(B)
                                             for _ in range(x.bit_count()-1)]
                assert sum(G)==n
                for a in (1,2,4):
                    nuevos = [tuple(z+a*(j==c) for j,z in enumerate(v))
                              for i,v in enumerate(sitios) for c in range(3) if A[i]>>c&1]
                    assert len(set(nuevos)) == len(nuevos)
                    Q = P.copy()
                    Q.subtract(G)
                    Q.update(a+g for g in G)
                    Q[a] -= L
                    assert Q == perfil(n+a,nuevos)[0]
    print('reglas con color',total,'admitidas',validos,'con triplicación',triples)


def completas():
    # Todos los acordes en la última variante de la inserción.
    for m in range(3,11):
        L = tuple(1+i%2 for i in range(m))
        t,u,x,T = 3,4,7,sum(L)
        n = t+u+x+T
        V,W = (1,2,u+T+x),(3,t+T+x,1)
        P = [(x,t+sum(L[:i]),u+sum(L[i:])) for i in range(m+1)]
        nombres = [V,W]+P
        extremos = []
        marcas = []
        def arista(v,w=None,j=None):
            b = menor([v,w]) if w else tuple(z if i!=j else 0 for i,z in enumerate(v))
            marcas.append(b)
            extremos.append((v,w))
            return 1<<(len(marcas)-1)
        a,b = arista(V,j=0),arista(V,j=1)
        c,d = arista(W,j=0),arista(W,j=2)
        U,R = arista(V,P[0]),arista(W,P[-1])
        y,z = arista(P[0],j=1),arista(P[-1],j=2)
        r = [arista(p,j=0) for p in P]
        F = [arista(v,w) for v,w in zip(P,P[1:])]
        ciclos = [a+b,c+d,a+U+r[0],b+U+y,c+R+r[-1],d+R+z]
        ciclos += [r[i]+f+r[i+1] for i,f in enumerate(F)]
        activo = y+z+sum(F)
        for i,j in combinations(range(m+1),2):
            if j>i+1:
                Q = arista(P[i],P[j])+sum(F[i:j])
                activo ^= Q
                ciclos.append(Q)
        ciclos.append(activo)
        assert len(ciclos)==len(marcas)-len(nombres)+1
        assert not reduce(xor,ciclos) and rango(ciclos)==len(ciclos)-1
        masa = []
        for C in ciclos:
            vertices = Counter(v for i,e in enumerate(extremos) if C>>i&1 for v in e)
            assert all(h%2==0 for h in vertices.values())
            masa.append(n-sum(menor([b for i,b in enumerate(marcas) if C>>i&1])))
        assert vertices[P[0]]==vertices[P[m]]==m+m%2
        Q = Counter(masa)
        Q.subtract(n-sum(b) for b in marcas)
        assert masa[-1] == n-x and Q==perfil(n,nombres)[0]
        assert sum(masa) == n+sum(n-sum(b) for b in marcas)
    print('acordes completos: 3 <= m <= 10')


def familia():
    casos = 0
    for a,b,c,d in product((1,2),repeat=4):
        t,u = a+b,c+d
        for x in (1+max(t,u),t+u+1):
            def sitios(L):
                T = sum(L)
                return [(a,b,u+T+x),(c,t+T+x,d)]+[(x,t+sum(L[:i]),u+sum(L[i:]))
                                                        for i in range(len(L)+1)]
            for m in range(4):
                for L in product((1,2),repeat=m):
                    old = sitios(L)
                    N = t+u+sum(L)+x
                    P = Counter([N-x]+[x+z for z in (a,b,c,d)+L])
                    P[x] -= m+3
                    P.subtract((a,b,c,d)+L)
                    assert perfil(N,old)[0] == P
                    for q in range(m+1):
                        h = q+1
                        nuevo = []
                        for i,v in enumerate(old):
                            ejes = (2,) if i==0 or 2<=i<q+2 else ((2,1) if i==q+2 else (1,))
                            for j in ejes:
                                nuevo.append(tuple(v[z]+h*(z==j) for z in range(3)))
                        assert nuevo == sitios(L[:q]+(h,)+L[q:])
                        Q = P.copy()
                        Q.subtract((x,N-x,h))
                        Q.update((x+h,N-x+h))
                        assert perfil(N+h,nuevo)[0] == Q
                        casos += 1
    print('familia',casos)


if __name__=='__main__':
    opciones(((2,1,1),(2,1,1)),False)
    opciones(((2,1,1),(1,2,1)),False)
    opciones(((3,1,1),(1,2,2)),True)
    W = ((3,1,1),(1,2,2))
    colores(W,opciones(W,True,True))
    V = ((2,1,1),(1,2,1))
    datos = opciones(V,True)
    colores(V,datos)
    completas()
    familia()
