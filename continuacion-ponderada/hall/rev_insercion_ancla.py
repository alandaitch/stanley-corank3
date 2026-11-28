"""Reconstruye el transporte de una ficha doble y controla todos los rayos del cono."""
from itertools import combinations
from functools import lru_cache
from random import Random
from anclas_ordenes import orden_valido

def build(n,M):
    ends=sorted(x for e in M for x in e);a,b=sorted(e[0] for e in M);s=set(ends)
    if not any(a<x<b for x in ends) and b>a+1:s.add((a+b)//2)
    base=sorted(s);loc=[tuple((base.index(x),base.index(y))) for x,y in M]
    tiles=[tuple((base[x],base[y]) for x,y in t) for t in orden_valido(len(s),[loc])]
    for v in reversed(range(n)):
        if v in s:continue
        nxt=min((x for x in s if x>v),default=n);pre=sorted(x for x in s if x<v)
        if nxt==n:tiles.extend(((x,v),) for x in reversed(pre))
        else:
            nn=[((x,v),) for x in pre]+[((v,nxt),)]
            for t in tiles:
                nn.append(t);nn.extend(((v,b),) for a,b in t if a==nxt)
            tiles=nn
        s.add(v)
    return tiles

def validate(n,M):
    tiles=build(n,M);slots={e for t in tiles for e in t};assert slots==set(combinations(range(n),2)) and sorted(t for t in tiles if len(t)>1)==[tuple(M)]
    # Para cada peso umbral A_j=1_{j<=r}, seguimos incrementos de diferencias entre filas.
    for r in range(n):
        delta=[0]*(n-1)
        for t in tiles:
            for x,y in t:
                if y>r:continue
                if x<n-1:delta[x]+=1
                if x>0:delta[x-1]-=1
            assert all(0<=d<=int(i<r) for i,d in enumerate(delta))

def main():
    R=Random(8512);count=0
    for n in range(4,11):
        for a,b,c,d in combinations(range(n),4):
            for M in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):validate(n,M);count+=1
    for _ in range(40):
        n=R.randrange(11,30);a,b,c,d=sorted(R.sample(range(n),4));M=R.choice((((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))));validate(n,M);count+=1
    print('casos universales',count)
if __name__=='__main__':main()
