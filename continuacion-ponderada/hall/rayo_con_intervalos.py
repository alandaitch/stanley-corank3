"""Realizaciones afines racionales de grafos y ventanas entre centros ponderados."""
from collections import Counter
from itertools import combinations
from math import gcd
from random import Random
from rayo_con_anclas_exteriores import ejecutar


def recta(p,q):
    a=p[1]*q[2]-p[2]*q[1];b=p[2]*q[0]-p[0]*q[2];c=p[0]*q[1]-p[1]*q[0]
    g=gcd(gcd(a,b),c)
    if next(k for k in (a,b,c) if k)<0:g=-g
    return a//g,b//g,c//g


def geometria(rng,objetivos,s,reservar=False):
    pendientes=list(range(1,1+len(objetivos)))
    Z=[(j+1,(j+1)**2+50000*(j+1),1) for j in range(s)]
    B=Z[:];zset=set(range(s));plane=[]
    # Cada condición futura recibe una recta portadora distinta.
    portadoras={recta(Z[j],(1,i,0)) for i,J in zip(pendientes,objetivos) for j in J}
    for i,J in zip(pendientes,objetivos):
        for j in J:
            base=Z[j];soporte=recta(base,(1,i,0))
            while True:
                x=rng.randrange(100,10**8);y=i*(x-base[0])+base[1];u=(x,y,1)
                if any(recta(v,u) in portadoras-{soporte} for v in B):continue
                if any((y-v[1]) in {(x-v[0])*h for h in pendientes} for v in B if v!=base):continue
                if x in {v[0] for v in B}:continue
                if any(a*x+b*y+c==0 for a,b,c in plane):continue
                break
            plane.extend(recta(v,u) for v in B);B.append(u)
    while reservar and len(B)<2*s:
        x=rng.randrange(100,10**8);y=rng.randrange(100,10**8);u=(x,y,1)
        if x in {v[0] for v in B}:continue
        if any(y-v[1] in {(x-v[0])*h for h in pendientes} for v in B):continue
        if any(a*x+b*y+c==0 for a,b,c in plane):continue
        plane.extend(recta(v,u) for v in B);B.append(u)
    n=len(B)
    ps=B+[(1,i,0) for i in pendientes]+[(0,1,0)]
    L={}
    for a,b in combinations(range(len(ps)),2):
        par=recta(ps[a],ps[b]);L.setdefault(par,set()).update((a,b))
    assert all(len(S&set(range(n)))<=2 for S in L.values())
    return list(L.values()),list(range(n,n+len(pendientes))),len(ps)-1,B


def prueba(rng,objetivos,s,res):
    L,A,p,B=geometria(rng,objetivos,s)
    Z=set(range(s));w={j:rng.randrange(2,10) for j in Z}
    ejecutar(B,Z,[],[rng.randrange(1,7) for q in A],w,1 if rng.random()<.6 else rng.randrange(2,10),
             list(range(s)),res,(L,A,p))


def main():
    rng=Random(87321);res=Counter()
    for k in range(2,7):
        for n in range(k+1,k+4):
            prueba(rng,[list(range(i,i+k)) for i in range(n-k+1)],n,res)
    for _ in range(17):
        s=rng.randrange(4,10)
        padres=sorted(rng.randrange(i) for i in range(1,s))
        prueba(rng,[(int(p),i) for i,p in enumerate(padres,1)],s,res)
    print(dict(res))

if __name__=='__main__':main()
