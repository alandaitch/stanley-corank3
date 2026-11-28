"""Comprueba por productos vectoriales las cuatro contracciones sobre una rejilla racional."""
from collections import Counter
from itertools import combinations
from math import gcd

def recta(x,y):
    v=[x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]
    h=gcd(*v);sg=1 if next(a for a in v if a)>0 else -1
    return tuple(sg*a//h for a in v)

def main():
    far=[(1,0,0),(0,1,0),(1,2,0),(1,5,0)]
    cloud=[(x,y,1) for x in range(11) for y in range(5)]
    P=far+cloud;degrees=[]
    for j,f in enumerate(far):
        r=Counter(recta(f,q) for q in P[j+1:])
        degrees.append(len(r)-1)
        print('centro',j,'grupos',len(r),'cortes',len(r)-1)
    for pesos in ([1]*len(P),list(range(314,310,-1))+list(range(256,311))):
        assert len(pesos)==len(P)
        for s,t in combinations(range(4),2):
            ancho=sum(pesos[s+1:t+1])
            c=1+ancho//min(pesos[t+1:])
            assert degrees[t]>c*degrees[s]
        print('las seis parejas no caben en el mismo eje; pesos de centros',pesos[:4])
if __name__=='__main__':main()
