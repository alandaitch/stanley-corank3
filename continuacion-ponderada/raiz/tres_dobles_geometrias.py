"""Busca obstrucciones firmadas en geometrías realizadas, con tres clases dobles marcadas."""
from collections import Counter
from itertools import combinations,permutations,product
from math import comb
from random import Random
from una_clase_doble import affine,finish
from tablero_rayos import allocate

def test(lines,mark,stats):
    V=set().union(*lines);n=len(V)+len(mark);P=set(mark)
    mass=lambda L:len(L)+len(P&L)
    order=sorted(lines,key=mass,reverse=True);A,B=order[:2];K=mass(A);J=mass(B)-2;k=n-K
    e=sum(not P&L for L in order);t=len(P)
    if J+1>=2*t:assert e>=(J+1)*(J+1-2*t)
    if len(P)!=3:return
    col=any(P<=L for L in order)
    crit=[sum(max(0,mass(L)-i-1) for L in order[1:]) for i in range(1,J+1)]
    if J>=k:return
    if e-int(not col)>=k//2+comb(J,2):
        stats['presupuesto_simple']+=1
        if len(V)>200:return
    code=allocate([k]*K+list(range(k-1,0,-1)),crit)[0]
    if code!='ok':stats['fallo_tablero']+=1
    # Dos cotas del certificado simple, alineadas con los dos grupos extremos.
    small=V-P;unit=sorted([len(L&small) for L in order if len(L&small)>=2],reverse=True)
    if len(unit)<2 or unit[0]==len(small):return
    found=False
    for schedule in permutations(P):
        top=unit[:2];present=set(small);oldw=1
        for step,q in enumerate(schedule):
            masses=sorted((sum(1+(i in P) for i in L&present)
                           for L in lines if q in L and L&present),reverse=True)
            extra=oldw if step else 0
            if len(masses)<2 or any(m>v+extra for m,v in zip(masses,top)) or any(m>oldw+1 for m in masses[2:]):break
            top=masses[:2];present.add(q);oldw=2
        else:found=True;break
    stats['doble_pared']+=found;stats['ningun_metodo']+=int(not found and code!='ok')
    if not found and code!='ok' and stats['ningun_metodo']<=3:
        print('Fallo de ambos moldes',n,sorted(P),[sorted(L) for L in lines if len(L)>=3])

def main():
    rng=Random(1874052);stats=Counter()
    for j in range(2000):
        m=rng.randrange(8,59);long=[];used=set()
        if j%3==0:
            L=tuple(range(rng.randrange(3,m-2)));long=[L];used=set(combinations(L,2))
        for _ in range(2*m):
            L=tuple(sorted(rng.sample(range(m),rng.randint(3,min(m-1,10)))))
            ps=set(combinations(L,2))
            if not ps&used:long.append(L);used|=ps
        ls=finish(m,long)
        for t in (3,rng.randrange(1,min(10,m-1))):
            test(ls,tuple(rng.sample(range(m),t)),stats)
    for q in [3,5,7,11,17]:
        ls=list(map(frozenset,affine(q)))
        for j in range(10):
            sample=set(rng.sample(range(q*q),rng.randint(q*q//2,q*q)))
            keep=[f for L in ls if len(f:=sample&L)>=2]
            test(keep,rng.sample(sorted(sample),3),stats)
    print(dict(stats))
if __name__=='__main__':main()
