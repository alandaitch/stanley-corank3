"""Control independiente de piezas de Ferrers y abanicos. Solo biblioteca estándar."""

from collections import Counter
from functools import lru_cache
from itertools import combinations,product
from math import comb


def area(a,b,c):
    return (b[1]-a[1])*(c[2]-a[2])-(b[2]-a[2])*(c[1]-a[1])


def borde(a,b):
    return any(x==y==0 for x,y in zip(a,b))


def choque(e,f):
    a,b=e
    c,d=f
    if a in f or b in f:
        return False
    if area(a,b,c)*area(a,b,d)<0 and area(c,d,a)*area(c,d,b)<0:
        return True
    # La ausencia de vértices internos a una arista se controla por separado.
    return False


def triangulacion(V):
    # Usar todos los puntos anteriores. No actualizar una frontera incremental.
    T=[]
    for i,p in enumerate(V):
        viejos=V[:i]
        oeste=[q for q in viejos if q[2]>p[2]]
        este=[q for q in viejos if q[1]>p[1]]
        dentro=[q for q in viejos if q[1]<=p[1] and q[2]<=p[2]]
        vecinos=[]
        if oeste:
            vecinos.append(max(oeste,key=lambda q:(q[1],q[2])))
        for q in sorted(dentro,key=lambda q:(q[1],-q[2])):
            if (p[2]==0 and q[2]==0 and q[1]==p[1]-1) or all(
                    r==q or r[1]<q[1] or r[2]<q[2] for r in viejos):
                vecinos.append(q)
        if este:
            vecinos.append(max(este,key=lambda q:(q[2],q[1])))
        T.extend((q,r,p) for q,r in zip(vecinos,vecinos[1:]))
    return T


def ideal(S,n):
    J=set()
    for p in S:
        J.update(product(*(range(x) for x in p)))
    hist=Counter(map(sum,J))
    return tuple(hist[i] for i in range(n-2))


def piezas(V,n):
    asignacion={}
    regiones={p:set() for p in V if min(p[1:])>0}
    hist=[0]*(n-1)
    for x in range(n-1):
        for y in range(n-1-x):
            candidatos=[p for p in regiones if x<p[1] and y<p[2]]
            p=min(candidatos,key=lambda v:(v[1]+v[2],v[1]))
            asignacion[x,y]=p[1]+p[2]
            if x:
                assert asignacion[x-1,y] <= asignacion[x,y]
            if y:
                assert asignacion[x,y-1] <= asignacion[x,y]
            u,v=p[1]-1-x,p[2]-1-y
            regiones[p].add((u,v))
            hist[u+v]+=1
    for P in regiones.values():
        assert (0,0) in P
        for x,y in P:
            assert x==0 or (x-1,y) in P
            assert y==0 or (x,y-1) in P
    return tuple(hist)


def rango(columnas):
    # Eliminación de Gauss en característica dos.
    base={}
    for x in columnas:
        while x:
            llave=x.bit_length()
            if llave in base:
                x^=base[llave]
            else:
                base[llave]=x
                break
    return len(base)


def cocadenas(n,S,T,E,sentido):
    aristas=[e for e,c in E.items() if c==2]
    recorrido={e:{} for e in aristas}
    for j,t in enumerate(T):
        for p,q in zip(t,t[1:]+t[:1]):
            e=tuple(sorted((p,q),key=sentido.get))
            if e in recorrido:
                recorrido[e][j]=1 if e[0]==p else -1
    for fila in recorrido.values():
        assert len(fila)==2 and sum(fila.values())==0
    for p in S:
        c=Counter()
        for e in aristas:
            if p in e:
                for j,x in recorrido[e].items():
                    c[j]+=x*(1 if e[1]==p else -1)
        assert all(x==0 for x in c.values())
    d0=[sum(1<<k for k,e in enumerate(aristas) if p in e) for p in S]
    d1=[sum(1<<k for k in recorrido[e]) for e in aristas]
    g1=[tuple(map(min,zip(*e))) for e in aristas]
    g2=[tuple(map(min,zip(*t))) for t in T]
    for x,y,z in product(range(n+1),repeat=3):
        primero=[v for v,(a,b,c) in zip(d0,S) if a<=x and b<=y and c<=z]
        segundo=[v for v,(a,b,c) in zip(d1,g1) if a<=x and b<=y and c<=z]
        tercero=sum(a<=x and b<=y and c<=z for a,b,c in g2)
        fuera=not any(x<a and y<b and z<c for a,b,c in S)
        r0,r1=rango(primero),rango(segundo)
        assert len(primero)==r0
        assert len(segundo)==r0+r1
        assert tercero==r1+int(fuera)
        assert bool(tercero)==fuera


def ensayo(n):
    puntos=[(n-s,y,s-y) for s in range(n+1) for y in range(s+1)]
    internos=[p for p in puntos if min(p)]
    contorno=[p for p in puntos if min(p)==0]
    pares=list(combinations(puntos,2))
    indice={p:i for i,p in enumerate(puntos)}
    clave={e:i for i,e in enumerate(pares)}
    sentido={v:i for i,v in enumerate(puntos)}
    prohibido=[]
    cruzan=[]
    for j,e in enumerate(pares):
        a,b=e
        prohibido.append(sum(1<<indice[p] for p in puntos if p not in e
                          and area(a,b,p)==0 and all(min(x,y)<=q<=max(x,y) for x,y,q in zip(a,b,p))))
        cruzan.append(sum(1<<i for i in range(j) if choque(e,pares[i])))
    @lru_cache(None)
    def grado(cara):
        return sum(map(min,zip(*cara)))
    series={}
    triangulos=0
    for mascara in range(1<<len(internos)):
        S=[p for i,p in enumerate(internos) if mascara>>i&1]
        V=sorted(S+contorno,key=sentido.get)
        bits=sum(1<<indice[p] for p in V)
        T=triangulacion(V)
        triangulos+=len(T)
        assert len(T)==3*n+2*len(S)-2
        superficies=[area(*f) for f in T]
        assert min(superficies)>0 and sum(superficies)==n*n
        E=Counter(tuple(sorted(e,key=sentido.get)) for f in T for e in combinations(f,2))
        assert all(c==(1 if borde(*e) else 2) for e,c in E.items())
        aristas=sum(1<<clave[e] for e in E)
        for e in E:
            i=clave[e]
            assert not (prohibido[i]&bits)
            assert not (cruzan[i]&aristas)
        if n<=6:
            cocadenas(n,S,T,E,sentido)
        h=ideal(S,n)
        A=piezas(V,n)
        assert h not in series or series[h]==A
        series[h]=A
        num=[0]*(n+1)
        for i,x in enumerate(h):
            for k,y in enumerate((1,-3,3,-1)):
                num[i+k]+=x*y
        esperado=[0]*(n+1)
        esperado[0]=1
        esperado[n]=-len(S)
        for f in T:
            esperado[grado(f)]-=1
        for e,c in E.items():
            if c==2:
                esperado[grado(e)]+=1
        assert num==esperado
        reverso=[0]+list(reversed(h))+[0]
        assert A==tuple(n-i-1+reverso[i+1]-reverso[i] for i in range(n-1))
    print('n, subconjuntos, triángulos, series',n,1<<len(internos),triangulos,len(series))
    if n<=6:
        print("Multigrados contrastados sobre F2", (1<<len(internos))*(n+1)**3)
    return series


@lru_cache(None)
def geometrias(m):
    pares=frozenset(combinations(range(m),2))
    candidatas=[L for k in range(3,m) for L in combinations(range(m),k)]
    aristas=[frozenset(combinations(L,2)) for L in candidatas]
    def rec(i,disponibles,L):
        yield L+tuple(disponibles)
        for j in range(i,len(candidatas)):
            if aristas[j]<=disponibles:
                yield from rec(j+1,disponibles-aristas[j],L+(candidatas[j],))
    return list(rec(0,pares,()))


def composiciones(n,m):
    if m==1:
        yield (n,)
    else:
        for j in range(1,n-m+2):
            for resto in composiciones(n-j,m-1):
                yield (j,)+resto


@lru_cache(None)
def recta(w):
    # Serie inversa de una recta por enumeración de las celdas de su escalera.
    c=sum(w)
    E=set()
    for i in range(1,len(w)):
        a=sum(w[:i])
        E.update(product(range(a),range(c-a)))
    A=Counter(c-2-x-y for x,y in E)
    return tuple(A[i] for i in range(c-1))


def casos(n,series):
    total=0
    for m in range(3,n+1):
        for w in composiciones(n,m):
            for L in geometrias(m):
                total+=1
                h=[0]*(n-2)
                A=[0]*(n-1)
                d=Counter(i for l in L for i in l)
                masas=[tuple(w[i] for i in l) for l in L]
                for j in range(3,n+1):
                    cuenta=comb(n,j)-sum(comb(sum(v),j) for v in masas)
                    cuenta+=sum((d[i]-1)*comb(w[i],j) for i in range(m))
                    for k in range(j-2):
                        h[n-j+k]+=cuenta*comb(j-3,k)*(-1)**k
                for lista in masas+[(1,)*a for a in w if a>1]:
                    for i,v in enumerate(recta(lista)):
                        A[i]+=v
                assert series[tuple(h)]==tuple(A)
    print('Geometrías ponderadas contrastadas',total)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Activá las aserciones.')
    for n in range(3,8):
        casos(n,ensayo(n))
