"""Extremos alternados. Recuento de divisores, ventanas y decisión por subconjuntos."""
from collections import Counter
from itertools import combinations, permutations, product, accumulate
from random import Random


def cortes(w):
    return tuple(accumulate(w,initial=0))


def paso(u,v,b):
    return all(any(x<=y<=x+b for y in cortes(v)) for x in cortes(u))


def subconjuntos(v,L,R,b):
    p=cortes(L)
    zonas=[(x,x+y-b) for x,y in zip(p,L) if y>b+1]
    def libre(x):
        return not any(i<x<j for i,j in zonas)
    total=sum(v)
    if not all(libre(total+x) for x in cortes(R)):
        return False
    tabla={0:0}
    for m in range(1<<len(v)):
        if m not in tabla: continue
        for i,y in enumerate(v):
            if m>>i&1:continue
            z=tabla[m]+y
            if libre(z): tabla[m|1<<i]=z
    return (1<<len(v))-1 in tabla


def pruebas():
    total=buenos=0
    for b in range(1,5):
        for v in combinations(range(1,b+2),min(3,b+1)):
            for R in ((b,), (b+2,), (b+1,b+2)):
                T=sum(v)+sum(R)+b
                for k in range(1,4):
                    for L in product(range(1,2*b+3),repeat=k):
                        if sum(L)>T:continue
                        U=L+(1,)*(T-sum(L))
                        r=subconjuntos(v,L,R,b)
                        assert r==any(paso(w+R,U,b) for w in permutations(v))
                        total+=1
                        buenos+=r
    print('Pasos puntuales',total,'factibles',buenos)


def comprobar(a,parejas,directo=False):
    Q=len(a)-len(parejas)
    P=[[] for _ in range(Q)]+parejas
    n=sum(a)
    g=[]
    Z=set()
    for i,L in enumerate(P):
        E=set(range(i))
        for x,y in L:
            assert x in E and y in E and x<Q and y<Q
            E-={x,y}
            assert tuple(sorted((x,y))) not in Z
            Z.add(tuple(sorted((x,y))))
        g.append(E)
    H=[[] for i in P]
    V=[[] for i in P]
    opciones=Counter()
    for i in range(1,len(a)):
        L=P[i]
        assert all(a[x]+a[y]>=a[i-1]+2 for x,y in L)
        H[i]=[a[x]+a[y] for x,y in L]
        if not L:continue
        viejos=g[i-1]
        if i==Q:
            W=[x for par in L for x in par if x!=i-1]
            assert set(W)<=viejos
            V[i-1]=[a[x] for x in W]
            viejos.difference_update(W)
            continue
        k=len(L)
        R=sorted(x for x in viejos if x>=Q)[:k]
        F=sorted(x for x in viejos if x<Q)[:k-1]
        assert len(R)==k and len(F)==k-1
        for j,x in enumerate(R):
            w=V[i-1]
            s=sum(H[i][:j])
            assert sum(w)<=s and sum(w)+a[x]>=s+H[i][j]-a[i-1]
            w.append(a[x])
            viejos.remove(x)
            if j<k-1:
                tomar=s+H[i][j]-sum(w)>=a[F[j]]
                opciones[tomar]+=1
                if tomar:
                    w.append(a[F[j]])
                    viejos.remove(F[j])
    sitios=[]
    anterior=[]
    for i in range(1,len(a)):
        f=H[i]+[a[x] for x in sorted(g[i])]+V[i][::-1]
        if i%2==0:f=f[::-1]
        M=sum(a[:i])
        assert sum(f)==M and paso(anterior,f,a[i-1])
        sitios.extend((n-M,x,M-x) for x in cortes(f)[1:-1])
        anterior=f
    lineas=[{i,x,y} for i,ps in enumerate(P) for x,y in ps]
    usados={frozenset(z) for L in lineas for z in combinations(L,2)}
    lineas.extend({i,j} for i,j in combinations(range(len(a)),2) if frozenset((i,j)) not in usados)
    objetivo=Counter({0:1})
    for L in lineas:objetivo[n-sum(a[i] for i in L)]-=1
    for i,x in enumerate(a):objetivo[n-x]+=sum(i in L for L in lineas)-1
    objetivo[n]=-sum(objetivo.values())
    assert len(sitios)==len(set(sitios))==-objetivo[n]
    assert all(min(v)>0 and sum(v)==n for v in sitios)
    # Sumar la serie de los divisores por columnas.
    if directo:
        numerador=Counter()
        for x in range(n):
            for y in range(n-x):
                h=max((w for u,v,w in sitios if x<u and y<v),default=0)
                for d,c in enumerate((1,-2,1)):
                    numerador[x+y+d]+=c
                    numerador[x+y+h+d]-=c
        assert numerador==objetivo
    return opciones


def casos():
    rng=Random(263)
    total=0
    usadas=Counter()
    def formar(U,k):
        if not k:yield [];return
        for e in U:
            yield from ([e]+w for w in formar([f for f in U if not set(e)&set(f)],k-1))
    for _ in range(1000):
        a=tuple(sorted(rng.randint(8,10) for j in range(6)))+(15,)*5
        U=list(combinations(range(6),2))
        L=[]
        for k in (2,0,1,2,3):
            posibles=[p for p in formar(U,k) if all(sum(a[i] for i in e)>=17 for e in p)]
            if not posibles:break
            p=rng.choice(posibles)
            U=[e for e in U if e not in p]
            L.append(p)
        if len(L)<5:continue
        usadas.update(comprobar(a,L,total<40))
        total+=1
    assert total>=40 and usadas[1] and usadas[0]
    print('Sistemas con sustitución',total,'vacío',usadas[0],'no vacío',usadas[1])
    print('Comparaciones por columnas',40)


if __name__=='__main__':
    assert __debug__
    pruebas()
    casos()
