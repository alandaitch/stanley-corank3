"""Prueba auxiliar en geometrías afines parciales, sin módulos externos."""
from collections import Counter
from itertools import product
from random import Random


def test(prime,points,b,u,m,W,rng):
    e=len(points)
    ray=Counter(x for x,y in points)
    slopes=[(rng.randrange(1,4*b+2) if rng.randrange(2) else 0,
             Counter((y-i*x)%prime for x,y in points)) for i in range(prime)]
    H=sum(max(c.values())-1 if d else sum(h-1 for h in c.values()) for d,c in slopes)
    sizes=list(ray.values())
    rng.shuffle(sizes)
    E=[]
    for i,h in enumerate(sizes):
        E.extend([sum(sizes[i+1:])]*h)
    T=E[0]
    extras=[2*b+3,1]
    simple=[u]*(m*H)+W*T+extras
    D=sum(simple)+sum(d for d,c in slopes)
    # Objetivo de edades por el numerador de cada transversal.
    numer=Counter()
    for d,c in slopes+[(v,{i:1 for i in range(e)}) for v in simple]:
        for h in c.values():
            numer[0]+=h-1+int(bool(d))
            numer[b]-=h
            if d:
                numer[d]-=1
            numer[h*b+d]+=1
    desired=Counter()
    for i in range(max(numer)+1):
        desired[i]=numer[i]+2*desired[i-1]-desired[i-2]
    profiles=[]
    for d,c in slopes:
        if d:
            profiles.append((d,sorted(i for v in c.values() for i in range(v))))
        else:
            for v in c.values():
                if v>1:
                    profiles.append((0,[0]*(e-v)+list(range(v))))
    previous={}
    actual=Counter()
    for i in reversed(range(e)):
        cells=list(extras)
        for d,x in profiles:
            cells.append(d+b*x[i])
            cells.extend([u]*(m*(x[-1]-x[i])))
            cells.extend(W*x[i])
        cells.extend(W*(T-E[i]))
        cells.extend([u]*(m*E[i]))
        h=0
        cuts=set()
        for z in cells:
            h+=z
            if z:
                cuts.add(h-1)
        assert h==D+b*E[i]
        for x in range(b):
            now={}
            for y in reversed(range(h)):
                age=0 if x==0 and y in cuts else 1+min(
                         previous.get(y,h+b),now.get(y+1,h+b))
                now[y]=age
                actual[age]+=1
            previous=now
    assert actual==+desired
    return sum(actual.values())


if __name__=='__main__':
    rng=Random(678301)
    areas=[]
    for p in [2,3,5]:
        grid=list(product(range(p),repeat=2))
        for b in range(1,7):
            for mode in range(4):
                for e in (1,min(4,p*p),min(8,p*p)):
                    points=rng.sample(grid,e)
                    if mode==0:
                        u,m,W=1,b,[]
                    else:
                        u=rng.randrange(1,b+2)
                        m=b//u+mode
                        V=m*u-b
                        W=[V] if V<=2 else [V-1,1]
                    areas.append(test(p,points,b,u,m,W,rng))
    print("Ejemplos",len(areas),"área",sum(areas),"máxima",max(areas))
