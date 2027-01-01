"""Comprobación de la inserción por sectores monótonos con varios centros."""
from collections import Counter
from functools import cache
from itertools import combinations,product
from random import Random


I = range(3)


@cache
def grado(l):
    return tuple((x,y,l-x-y) for x in range(l+1) for y in range(l-x+1))


@cache
def hasta(d):
    return frozenset(t for l in range(d+1) for t in grado(l))


def domina(t,u):
    return all(t[i]>=u[i] for i in I)


@cache
def sube(t,i,k=1):
    v = list(t)
    v[i] += k
    return tuple(v)


@cache
def divisores(t):
    return frozenset(product(*(range(j+1) for j in t)))


def cierre(T):
    return frozenset().union(*(divisores(t) for t in T))


def perfil(d,G):
    cuenta = Counter(map(sum,G))
    return [cuenta[l] for l in range(d+1)]


def empatados(A,B):
    a = [x-y for x,y in zip(A,B)]
    i,j,k = sorted(I,key=a.__getitem__)
    c = list(A)
    c[i] = B[i]+a[j]
    for U in A,B:
        v = [x-y for x,y in zip(U,c)]
        assert v.count(max(v))>=2
    return tuple(c)


def prueba(d,centros,s,C,G):
    psi = lambda v: sube(v,s[v])
    F = hasta(d)-G
    E = F-C
    J = hasta(d+1)-C-{psi(v) for v in E}
    T = set(grado(d+1)) & J
    assert G.isdisjoint(C)
    A = all(s[sube(v,j)]==s[v] for v in E if sum(v)<d for j in I
            if sube(psi(v),j) not in C)
    B = all(any(sube(v,j) in J for j in I) for v in J&F)
    fuerte = all(any(sube(v,j) in J and s[sube(v,j)]==s[v]
                     for j in I) for v in J&F)
    R = [l+1-sum(max(0,l+1-sum(z)) for z in centros) for l in range(d+2)]
    H = [0]+perfil(d,G)
    H = [a+b for a,b in zip(H,R)]
    assert perfil(d+1,J)==H
    assert A==(cierre(J)==J)
    assert (A and B)==(cierre(T)==J)
    if not A:
        return 'falla A'
    if not B:
        return 'falla B'
    U = cierre({psi(t) for t in T})
    assert fuerte==all(psi(v) in U for v in J)
    for w in (2,3,4):
        H = [0]+H
        for i,a in enumerate(R):
            H[i] += a
        K = cierre({sube(t,s[t],w-1) for t in T})
        real = perfil(d+w,K)
        assert all(a<=b for a,b in zip(real,H))
        assert (H==real)==fuerte
    return 'todo peso' if fuerte else 'solo peso uno'


def firmas(d):
    etiquetas = set()
    esfera = hasta(d+1)
    for c in product(range(d+3),repeat=3):
        if min(c):
            continue
        f = {u:max(I,key=lambda i:u[i]-c[i]) for u in esfera}
        clave = tuple(f[u] for u in esfera)
        if clave not in etiquetas:
            etiquetas.add(clave)
            yield f
    for a,b in ((1,2),(2,1),(2,3)):
        def sector(v):
            valores = (a*v[0],b*v[1]-2,v[2]**2-1)
            return max(I,key=valores.__getitem__)
        yield {v:sector(v) for v in esfera}


def control(d):
    D = d+3
    azar = Random(137)
    datos = Counter()
    total = parejas = 0
    candidatos = sorted(hasta(d+1)-{(0,0,0)})
    for A,B in combinations(candidatos,2):
        empatados(A,B)
        parejas += 1
    for s in firmas(d):
        total += 1
        for v,i in s.items():
            for j in I:
                u = sube(v,j,1 if j==i else -1)
                if u in s:
                    assert s[u]==i
        imagen = {sube(v,s[v]) for v in hasta(d)}
        assert len(imagen)==len(hasta(d))
        centros = sorted(set(candidatos)-imagen)
        for m in range(2,D//2+1):
            for A in combinations(centros,m):
                if sum(D-sum(u) for u in A)>D:
                    continue
                if any(sum(map(max,zip(u,v)))<d+2 for u,v in combinations(A,2)):
                    continue
                C = {v for v in hasta(d+1) if any(domina(v,z) for z in A)}
                assert all((v in C)==(sube(v,s[v]) in C) for v in hasta(d))
                T = [v for v in grado(d) if v not in C]
                fin = 1<<len(T)
                mascaras = range(1,fin) if d<=2 else [fin-1,azar.randrange(1,fin)]
                for mask in mascaras:
                    G = cierre({t for j,t in enumerate(T) if mask>>j&1})
                    datos[prueba(d,A,s,C,G)] += 1
    print('d',d,'parejas',parejas,'firmas',total,'ensayos',sum(datos.values()))
    for nombre,cantidad in sorted(datos.items()):
        print(nombre,cantidad)


if __name__=='__main__':
    assert __debug__
    for d in (1,2,3):
        control(d)
