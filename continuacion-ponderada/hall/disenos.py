"""Marca una escalera con rectángulos; verifica distancias y controles geométricos."""
from collections import Counter
from itertools import combinations,product
from math import comb


def escalera(m,s):
    E=set();U=set();y=0
    for j in range(s-1,0,-1):
        width=m*j;r=width%(m+1)
        for x,dy in product(range(width),range(m)):
            v=x,y+dy;E.add(v)
            if x<r:
                mark=x==r-1
            else:
                mark=((x-r)%(m+1)==m or dy==m-1)
            if mark:U.add(v)
        y+=m
    return E,U


def dist(E,U):
    d={}
    for x,y in sorted(E,key=sum,reverse=True):
        if (x,y) in U:d[x,y]=0
        else:d[x,y]=1+min(d[v] for v in ((x+1,y),(x,y+1)) if v in E)
    return d


def grupo_punto(L,p):
    return [sorted(l-{p}) for l in L if p in l]


def controles(L,p,q,a):
    G=grupo_punto(L,p);s=len(G);m=len(G[0])
    assert all(len(g)==m for g in G) and len({len(l) for l in L})==1
    points=set.union(*(set(l) for l in L))
    assert all(sum({x,y}<=l for l in L)==1 for x,y in combinations(points,2))
    E0,U0=escalera(m,s)
    E={(q*x+i,q*y+j) for x,y in E0 for i,j in product(range(q),repeat=2)}
    U={(q*x+q-1,q*y+q-1) for x,y in U0}
    d=dist(E,U);W=m*s*q;n=W+a;Ltotal=len(L)
    k=sum(p not in l for l in L);T=Counter()
    for i,j,h in product(range(q),range(q),range(m)):T[q*h+i+j]+=k*(m-h)
    assert Counter(d.values())==T
    # Comparar con el numerador completo del dual ponderado.
    h=Counter()
    for (x,y),dv in d.items():
        h.update(x+y+z for z in range(a+W-2-x-y-dv))
    rhs=Counter({0:1})
    weights={x:(a if x==p else q) for x in points}
    for l in L:rhs[n-sum(weights[x] for x in l)]-=1
    for v in points:rhs[n-weights[v]]+=sum(v in l for l in L)-1
    for j in range(n-2):
        assert h[j]-3*h[j-1]+3*h[j-2]-h[j-3]==rhs[j]
    return len(E),sum(h.values())


def normal(v,q):
    k=next(c for c in v if c);a=pow(k,-1,q)
    return tuple((x*a)%q for x in v)


def proyectivo(q):
    P={normal(v,q) for v in product(range(q),repeat=3) if any(v)}
    return [frozenset(v for v in P if sum(a*b for a,b in zip(v,w))%q==0) for w in sorted(P)]


def afin(q):
    P=list(product(range(q),repeat=2))
    return [frozenset((x,y) for x,y in P if (x==b if m==q else (y-m*x)%q==b))
            for m,b in product(range(q+1),range(q))]


def main():
    tested=0;cells=0
    for m in range(1,16):
        for u,dif in product(range(1,4),[0,1]):
            s=u*(m+1)+dif
            if m*s>190:continue
            E,U=escalera(m,s);F=Counter(dist(E,U).values())
            k=(m*s*(s-1))//(m+1)
            assert F==Counter({j:k*(m-j) for j in range(m)})
            tested+=1;cells+=len(E)
    print('parámetros puramente aritméticos',tested,'celdas',cells)
    for q in (2,3,5,7):
        for f in (proyectivo,afin):
            L=f(q);p=next(iter(L[0]))
            print(f.__name__,q,'exterior común 2, centro 7',controles(L,p,2,7))


if __name__=='__main__':main()
