"""Puntos proyectivos racionales. Comprueba todos los determinantes y las columnas posibles."""
from itertools import combinations,permutations
from math import gcd
from collections import Counter
def cross(a,b):
    u=(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
    div=gcd(gcd(abs(u[0]),abs(u[1])),abs(u[2]))
    if not div:return u
    div*=next(1 if x>0 else -1 for x in u if x)
    return tuple(x//div for x in u)
def incidence(points):
    return {cross(a,b):tuple(i for i,v in enumerate(points) if sum(q*x for q,x in zip(cross(a,b),v))==0)
            for a,b in combinations(points,2)}
def column(k,g):
    M=[0]*(k-g)+list(range(g))
    paths=set(permutations(M))
    valid=[seq for seq in paths if seq[-1]==0 and all(abs(a-b)<=1 for a,b in zip(seq,seq[1:]))]
    return sorted(set(s[0] for s in valid))
def main():
    Q=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)]
    qlines=incidence(Q)
    for m in range(2,30):
        A=(1,m,m*m)
        ps=[cross(A,L) for L in qlines]
        if len(set(ps))!=len(ps) or any(p in Q for p in ps):continue
        break
    space=incidence(Q+ps);assert len(space[A])==len(ps)
    cost=0
    for i,v in enumerate(ps,len(Q)):
        groups=[sum(j<7 for j in E) for L,E in space.items() if i in E and L!=A]
        assert sum(groups)==7 and sum(g>1 for g in groups)==1
        cost+=min(column(7,max(groups)))
    print('Recta A',A,'núcleo',Q,'secantes',dict(Counter(len(v) for v in qlines.values())),
          'puntos en A',len(ps),'pendiente mínima en primer piso',cost,'plazas iniciales',6)
    assert cost==12
    print('Columnas de grupos únicos',[(g,column(7,g)) for g in range(2,8)])
if __name__=='__main__':main()
