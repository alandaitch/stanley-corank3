"""Incidencia sobre Q con los siete tipos de triple que admite un solo centro."""
from itertools import combinations,product
from math import gcd
from random import Random
from incidencias_frontera import check
def lines(P):
    L={}
    for i,j in combinations(range(len(P)),2):
        a=P[i][1]-P[j][1];b=P[j][0]-P[i][0];c=-a*P[i][0]-b*P[i][1]
        d=gcd(gcd(abs(a),abs(b)),abs(c))
        if (a,b,c)<(0,0,0):d=-d
        L.setdefault((a//d,b//d,c//d),set()).update((i,j))
    return list(map(frozenset,L.values()))
def main():
    r=Random(354763);choices=list(product(range(1,5),range(-3,4)))
    for _ in range(35000):
        roots=r.sample(choices,6)
        P=[(0,0),*roots,*[(-x,-y) for x,y in roots]]
        L=lines(P)
        if max(map(len,L))>3:continue
        for _ in range(16):
            B=set(r.sample(range(1,13),6));C=set(range(1,13))-B
            types=sorted(set(tuple(sorted('H' if i==0 else 'B' if i in B else 'C' for i in t)) for t in L if len(t)==3))
            if len(types)<7:continue
            w=[11]+[7 if i in B else 3 for i in range(1,13)]
            s,v=check(L,{0},B,C,w,[0])
            print('Coordenadas',P);print('Clases de peso siete',sorted(B))
            print('Triples',[(sorted(t),''.join(sorted('H' if i==0 else 'B' if i in B else 'C' for i in t))) for t in L if len(t)==3])
            print('Pisos',s,'monomios',v);return
    raise AssertionError('sin ejemplo')
if __name__=='__main__':main()
