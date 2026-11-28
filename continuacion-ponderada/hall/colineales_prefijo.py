"""Verifica simultáneamente todos los refinamientos de cortes por conteo de triples."""
from itertools import accumulate,combinations
from collections import Counter
from random import Random

def partes(n):
    for t in range(n//3+1):
        for d in range((n-3*t)//2+1):yield t,[3]*t+[2]*d+[1]*(n-3*t-2*d)

def symbolic():
    ntests=0
    for n in range(2,65):
        ps=[(t,{0,*list(accumulate(v))[:-1]}) for t,v in partes(n)]
        # Para cada perfil nuevo, los únicos t prohibidos son los segundos huecos consecutivos.
        for t,x in ps:
            bad={j for j in range(n) if j not in x and j-1 not in x}
            for s,y in ps:
                if s>=t:
                    assert y.isdisjoint(bad);ntests+=1
    return ntests

def samples():
    r=Random(785);stats=Counter()
    for _ in range(140):
        m=r.randint(5,21);k=r.randint(2,9);g=r.randint(0,5);b=r.randint(1,8)
        # Para una recta central, las parejas exteriores sólo pueden repetirse dentro del mismo bloque.
        edges=set();part=[]
        for center in range(k):
            available=set(range(m));blocks=[]
            for group in sorted((r.sample(range(m),r.choice((2,3))) for _ in range(30)),key=lambda _:r.random()):
                e=set(combinations(sorted(group),2))
                if set(group)<=available and edges.isdisjoint(e):blocks.append(tuple(group));edges|=e;available-=set(group)
            blocks.extend((v,) for v in available);part.append(sorted(map(len,blocks),reverse=True))
        w=[r.randint(b,3*b) for p in range(k)];order=sorted(range(k),key=lambda j:-part[j].count(3));Lmass=g*b;last=[];total=m*b
        for p in order:
            G=(([Lmass] if Lmass else [])+[b*s for s in part[p]]);cuts=list(accumulate(G))[:-1];tops=[(c-1,total+Lmass-c-1) for c in cuts]
            assert all(any(x<=u and y<=v for u,v in tops) for x,y in last)
            Lmass+=w[p];last=tops
        stats['geometrías']+=1;stats['transiciones']+=k-1
    return stats
if __name__=='__main__':print('comparaciones de particiones',symbolic(),dict(samples()))
