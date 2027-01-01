"""RRLX1–3. Python 3.12, aritmética exacta y aserciones activas."""
from collections import Counter
from fractions import Fraction
from math import lcm
from random import Random

from aplanar_perfiles import amplitud, centros, entrada, extremo, grupos, perfil
from ternas_y_lineas import comprobar, estructura


registro = Counter()


def mayorada(a,x):
    return (len(a)==len(x) and sum(a)==sum(x) and
            all(i>=j for i,j in zip(perfil(sorted(a)),perfil(sorted(x)))))


def recortar(a,y):
    """RRLX1. El signo se elige al comparar las dos sumas."""
    assert len(a)==len(y)>0
    d = sum(y)-sum(a)
    if d<0:
        return [-t for t in recortar([-x for x in a],[-x for x in y])]
    v = sorted(a)
    sobrante = d
    for i in range(1,len(v)):
        costo = i*(v[i]-v[i-1])
        if sobrante<costo:
            break
        sobrante -= costo
    else:
        i = len(v)
    umbral = v[i-1]+Fraction(sobrante,i)
    z = [max(u,umbral) for u in a]
    assert mayorada(z,y)
    return z


def centrado(z,y):
    """Redondeo de permutaciones, §§1–2, con los dos márgenes iguales."""
    assert mayorada(z,y)
    umbral = Fraction(min(y)+max(y),2)
    activos = [(u,u,u,u) for u in sorted(y)]
    salida = []
    for x in z:
        i = next(j for j,a in enumerate(activos) if a[0]>=x)
        b,_,r,v = activos.pop(i)
        if b==x:
            salida.append(v)
            continue
        assert i
        a,l,_,u = activos.pop(i-1)
        assert a<x<b and u<=v
        w = a+b-x
        centro = min(r,max(umbral,l))
        if w-u<=r-centro:
            queda,sale = u,v
        else:
            queda,sale = v,u
        assert l-centro<=w-queda<=r-centro
        activos.insert(i-1,(w,l,r,queda))
        salida.append(sale)
    assert sorted(salida)==sorted(y)
    assert all(2*abs(u-v)<=amplitud(y) for u,v in zip(perfil(salida),perfil(z)))
    return salida


def intermedia(x,b,U,V,D):
    m = len(x)
    q = m//2
    B = perfil(b)
    T = sorted(x,reverse=True)
    R = T[q:]+T[:q]
    W = [u-v for u,v in zip(U,V)]
    assert all(v<=r<=u for u,v,r in zip(U,V,perfil(R)))
    if W[q]<D or D==0:
        registro['rotación directa'] += 1
        assert all(abs(r-z)<=D for r,z in zip(perfil(R),B))
        return R
    l = next(i for i,v in enumerate(W) if v>=D)-1
    t = next(i for i in reversed(range(m+1)) if W[i]>=D)+1
    assert l<q<t
    y = R[l:t]
    a = b[l:t]
    registro['subir' if sum(a)<sum(y) else 'bajar' if sum(a)>sum(y) else 'iguales'] += 1
    z = recortar(a,y)
    g = R[:l]+centrado(z,y)+R[t:]
    G = perfil(g)
    assert sorted(g)==sorted(x)
    assert all(2*abs(h-s)<=3*D for h,s in zip(G,B))
    while True:
        for j in range(1,m):
            d = g[j-1]-g[j]
            if (G[j]>U[j] and d>0) or (G[j]<V[j] and d<0):
                assert W[j]>=D
                G[j] -= d
                g[j-1],g[j] = g[j],g[j-1]
                registro['reparaciones'] += 1
                break
        else:
            break
    assert all(v<=h<=u and 2*abs(h-s)<=3*D for v,h,u,s in zip(V,G,U,B))
    return g


def ordenar(datos,bloques,D,unico=False,bajo=False):
    """El montaje de RRLX3 usa la misma interfaz de APLEX4."""
    n = len(next(iter(datos.values())))
    q = n//2
    assert n==2*q and len(datos) in (1,3)
    m = 2*lcm(*(len(A) for A in bloques))
    D *= m
    e = {u:[m*v for v in x] for u,x in datos.items()}
    b = [0]*n
    for A in bloques:
        media, = {sum(x[i] for i in A)//len(A) for x in e.values()}
        for i in A:
            b[i] = media
    assert all(mayorada(b,x) and amplitud(x)<=D for x in e.values())

    def orden_extremo(x,s):
        f = extremo([s*v for v in x],bloques,[s*v for v in b],3*D//2)
        return [s*v for v in f]

    if len(e)==1:
        u, = e
        filas = [(u,orden_extremo(e[u],-1 if bajo else 1))]
    else:
        y = min(e,key=lambda t:sum(sorted(e[t],reverse=True)[:q]))
        a,c = [i for i in e if i!=y]
        F = orden_extremo(e[a],1)
        H = orden_extremo(e[c],-1)
        U = perfil(sorted(e[a],reverse=True))
        V = perfil(sorted(e[c]))
        G = intermedia(e[y],b,U,V,D)
        assert F[0]==max(F) and H[-1]==max(H)
        assert all(x>=y>=z for x,y,z in zip(perfil(F),perfil(G),perfil(H)))
        filas = [(a,F),(y,G),(c,H)]
    for u,w in filas:
        assert sorted(w)==sorted(e[u])
        assert all(abs(x-z)<=4*D for x,z in zip(perfil(w),perfil(b)))
    return [(u,[v//m for v in w]) for u,w in filas]


def ensayos():
    rng = Random(3705)
    recortes = Counter()
    for _ in range(1000):
        n = rng.randint(2,50)
        x = sorted(2*rng.randrange(-20,21) for _ in range(n))
        b = [(u+v)//2 for u,v in zip(x,rng.sample(x,n))]
        h = rng.randint(1,n)
        p = rng.randint(0,h)
        a = rng.sample(b,h)
        y = x[:p]+x[n-h+p:]
        z = recortar(a,y)
        recortes['subir' if sum(a)<sum(y) else 'bajar' if sum(a)>sum(y) else 'iguales'] += 1
        centrado(z,y)
    print('Recortes',sorted(recortes.items()))
    for k in range(480):
        bloques = grupos([2*rng.randint(1,6) for _ in range(1+k%5)])
        n = sum(map(len,bloques))
        medias = sorted([rng.randrange(-20,21) for _ in bloques],reverse=k%2)
        datos = {u:[0]*n for u in range(3)}
        for u,x in datos.items():
            for A,t in zip(bloques,medias):
                v = [rng.randrange(1+k%14) for _ in range(len(A)//2)]
                saltos = v+[-w for w in v]
                rng.shuffle(saltos)
                for i,s in zip(A,saltos):
                    x[i] = t+s
        ordenar(datos,bloques,max(map(amplitud,datos.values())))
    print('Ternas',sorted(registro.items()))
    registro.clear()
    cuenta = Counter()
    for d in (2,3):
        for r in range(12):
            bloques = [[set(range(11))],
                       [{0,1,2},{0,3,4,5},{4,6,7,8,9}],
                       [{0,1,2,3},{3,4,5,6},{3,7,8,9}]][r%3]
            n,capas,pares,lineas = estructura(bloques,d,rng)
            t = len(set().union(*bloques))
            delta = 1+r%5
            M = 18*delta
            w = [M+rng.randint(0,delta) for _ in range(n)]
            if r<6:
                w[:t] = [M+(r//3)*delta]*t
            w[-2:] = [M,M+delta]
            F,E = entrada(w,capas,pares,min(bloques[0]))
            F += centros(w,bloques,pares,E,cuenta,ordenador=ordenar)
            comprobar(w,F,lineas,cuenta)
            cuenta['sistemas'] += 1
            cuenta['fuera de TELX1'] += int(2*M<(n-t)*delta)
    print('Geometrías',sorted(cuenta.items()))
    print('Operaciones',sorted(registro.items()))


if __name__=='__main__':
    ensayos()
