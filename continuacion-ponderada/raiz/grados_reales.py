"""Reconstruye las incidencias y comprueba el filtro en espacios lineales auténticos."""
from collections import Counter
from itertools import combinations
from random import Random
from grados_sin_dobles import test
from una_clase_doble import finish,affine

def verify(lines,D,stats):
    universe=set().union(*lines);V=len(universe)-3
    assert len(D)==3
    edges=Counter(frozenset(pair) for L in lines for pair in combinations(L,2))
    assert len(edges)==len(universe)*(len(universe)-1)//2 and set(edges.values())=={1}
    pure=[L for L in lines if not L&D]
    degree={x:sum(x in L for L in pure) for x in universe-D}
    assert sum(t*(t-1)//2 for t in degree.values())<=len(pure)*(len(pure)-1)//2
    for L in lines:
        assert sum(degree[x] for x in L-D)<=len(pure)+(len(L)-1)*int(not L&D)
        for x in degree:
            if x not in L:assert degree[x]>=len(L)-3
    ordered=sorted(lines,key=lambda L:len(L)+len(L&D),reverse=True)
    A,B=ordered[:2];K=len(A)+len(A&D);J=len(B)+len(B&D)-2;e=len(pure)
    H=max((len(L) for L in pure),default=0)
    assert test(J,V+6-K,K,e,H,len(A&D),len(B&D),len(A&B&D)),(D,lines)
    stats['espacios']+=1;stats['pares']+=len(edges);stats['rectas']+=len(lines);stats['max_puntos']=max(stats['max_puntos'],len(universe))

def main():
    rng=Random(119790);stats=Counter()
    for run in range(480):
        if run%4==0:
            q=rng.choice([2,3,5,7]);ls=affine(q)
            pts=set(rng.sample(range(q*q),rng.randrange(4,q*q+1)))
            lines=[frozenset(pts&set(L)) for L in ls if len(pts&set(L))>=2]
            if len(lines)<2:continue
        else:
            n=rng.randint(5,35);long=[];used=set()
            for _ in range(3*n):
                g=sorted(rng.sample(range(n),rng.randint(3,min(n-1,10))))
                edges=set(combinations(g,2))
                if not edges&used:used|=edges;long.append(g)
            lines=[frozenset(z) for z in finish(n,long)]
        D=set(rng.sample(sorted(set().union(*lines)),3))
        verify(lines,D,stats)
    print(dict(stats))
if __name__=='__main__':main()
