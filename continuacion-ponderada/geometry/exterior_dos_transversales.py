"""Dos transversales grandes y sendos sistemas cíclicos de cuádruples auténticas."""
from itertools import combinations
from math import comb
from cuartos_en_cuadros import fill

def verify(n,g):
    rays=[{(i,j) for j in range(g)} for i in range(n)]
    four=[{((i+a)%n,j) for a in (0,1,4,10)} for i in range(n) for j in range(2,g)]
    principal=[{(i,j) for i in range(n)} for j in (0,1)]
    pairs=set()
    for l in rays+four+principal:
        cs=set(combinations(sorted(l),2));assert not cs & pairs;pairs|=cs
    W=n*g;area=g*g*comb(n,2)
    ordinary=comb(W,2)-len(pairs)
    assert ordinary==area-6*len(four)-2*comb(n,2)
    assert 2*(n-2)+2*len(four)>W-g-1
    T=n-g+1;R=T+n
    assert any(R<1+g*j<=W-n for j in range(1,n-1))
    E={(g*j+x,g*h+y) for j in range(n-1) for h in range(n-1-j) for x in range(g) for y in range(g)}
    assert len(E)==area
    assert fill(E,[(n-2,0,0),(n-2,n-1,0)],(ordinary,0,len(four)))
    return area,len(four)
if __name__=='__main__':
    for n,g in ((23,5),(31,7),(37,9),(43,11)):
        A,q=verify(n,g)
        print('rayos',n,'tamaño',g,'exteriores de cuatro',q,'casillas',A)
