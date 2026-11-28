"""Control independiente del ejemplo de C en una matroide simple."""
from collections import Counter
from itertools import combinations
from math import gcd
from functools import reduce
def cross(v,w):
    a,b,c=v;x,y,z=w
    h=(b*z-c*y,c*x-a*z,a*y-b*x);d=reduce(gcd,map(abs,h));h=tuple(x//d for x in h)
    return tuple(-x for x in h) if next(x for x in h if x)<0 else h
p=[(1,0,0),(0,1,0),(1,2,0),(1,5,0)]+[(x,y,1) for x in range(11) for y in range(5)]
alllines={cross(a,b) for a,b in combinations(p,2)}
g=[[tuple(j for j in range(i+1,len(p)) if sum(a*b for a,b in zip(p[j],l))==0)
    for l in alllines if sum(a*b for a,b in zip(p[i],l))==0] for i in range(4)]
g=[[v for v in u if v] for u in g]
for i,u in enumerate(g):assert sorted(j for v in u for j in v)==list(range(i+1,len(p)))
for name,wt in [('unitario',[1]*59),('distintos',[314,313,312,311]+list(reversed(range(256,311))))]:
    bound=[]
    for s,t in combinations(range(4),2):
        d=sum(wt[s+1:t+1]);gap=min(sum(wt[i] for i in b) for b in g[t])
        a,b=len(g[s])-1,len(g[t])-1;limit=(d//gap+1)*a
        assert b>limit
        bound.append((s,t,a,b,d,gap,limit))
    print(name,'cortes por fila',[len(v)-1 for v in g],'pares (s,t,#s,#t,D,paso,max)',bound)
