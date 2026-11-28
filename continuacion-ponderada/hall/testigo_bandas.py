"""El contraejemplo a bandas admite marcas mediante una pila verificada."""
from itertools import accumulate,permutations,product,combinations
from functools import lru_cache
from collections import Counter
from bandas import completo,objetivo
from bandas_dp import bandas_dp


def escal(w):
    W=sum(w)
    return set().union(*(set(product(range(W-l),range(l))) for l in list(accumulate(w))[:-1]))


def pila(L,w,first):
    m=len(w)
    @lru_cache(None)
    def rec(rest,old):
        pts=set(rest)
        for v in ([first] if len(rest)==m else rest):
            gr=[l&pts-{v} for l in L if v in l and l&pts-{v}]
            if len(gr)<2:continue
            weights=[sum(w[x] for x in g) for g in gr];seen=set()
            for order in permutations(weights):
                if order in seen:continue
                seen.add(order)
                cuts=tuple(accumulate(order))[:-1]
                if old and not all(any(c<=h<=c+w[v] for h in old) for c in cuts):continue
                nex=tuple(sorted(pts-{v}))
                if any(set(nex)<=l for l in L):return ((v,order),)
                tail=rec(nex,cuts)
                if tail:return ((v,order),)+tail
        return None
    return rec(tuple(range(m)),())


def main():
    import json
    r=3; p=9
    G=tuple(frozenset(range(i*r,(i+1)*r)) for i in range(3))
    L=completo(p+1,[{p,*g} for g in G]+[{i,r+j,2*r+(i+j)%r} for i,j in product(range(r),repeat=2)])
    w=[6,2,1,1,5,2,1,2,5,1]
    ans,ev=bandas_dp(G,L,p,w);assert ans is False
    P=pila(L,w,p);assert P
    E=escal(P[0][1]);U={x for x in E if (x[0]+1,x[1]) not in E and (x[0],x[1]+1) not in E}
    S=set();z=0
    for v,orden in P[1:]:
        S.update((x,y,h) for x,y in escal(orden) for h in range(z,z+w[v]))
        z+=w[v]
    for x,y,z in S:
        if not any(t in S for t in ((x+1,y,z),(x,y+1,z),(x,y,z+1))):U.add((x,y))
    h=Counter(min((a-x)+(b-y) for a,b in U if a>=x and b>=y) for x,y in E)
    assert h==objetivo(L,p,w)
    print(json.dumps({'bandas':False,'estados_DP':ev,'peso':w,'composicion':P[0][1],
        'marcas':sorted(U),'distancias':dict(sorted(h.items())),'pila':P}))

if __name__=='__main__':main()
