"""Compone paneles rectangulares por punto y recta; busca anidar sus extremos."""
from collections import Counter
from itertools import accumulate, combinations, permutations,product
from functools import lru_cache
from random import Random


@lru_cache(None)
def cortes(valores):
    return sorted(set(tuple(accumulate(p)) for p in permutations(valores)))


def varios(grupos,rectas,p,w,limite=70000):
    contador=0
    for G in permutations(grupos):
        for perm in product(*(permutations(g) for g in G[:-1])):
            contador+=1
            if contador>limite:return None,contador
            prev={():[]}
            for idx,orden in enumerate(perm):
                later=set().union(*G[idx+1:])
                for v in orden:
                    bloques=tuple(sorted(sum(w[x] for x in L&later) for L in rectas
                                         if p not in L and v in L and L&later))
                    if len(bloques)>7:return None,contador
                    nxt={}
                    for nuevo in cortes(bloques):
                        for viejo,path in prev.items():
                            if not viejo or all(any(e<=h<=e+w[v] for h in viejo) for e in nuevo):
                                nxt[nuevo]=path+[(v,nuevo)];break
                    prev=nxt
                    if not prev:break
                if not prev:break
            if prev:
                return (G,next(iter(prev.values()))),contador
    return False,contador


def completo(n,l):
    L=[frozenset(z) for z in l];pares=set(combinations(range(n),2))
    for b in L:
        ts=set(combinations(sorted(b),2));assert ts<=pares;pares-=ts
    return L+[frozenset(x) for x in pares]


def objetivo(L,p,w):
    res=Counter()
    for l in L:
        if p in l:continue
        a=[w[v] for v in sorted(l)]
        for i in range(len(a)-1):
            for x in range(a[i]):
                for y in range(sum(a[i+1:])):res[x+y]+=1
    return res


def validar(ans,L,p,w):
    G,path=ans
    z=0;U=[];E=set()
    for v,cortesfila in path:
        assert all(b>a for a,b in zip((0,)+cortesfila,cortesfila))
        for end in cortesfila: U.append((end-1,z+w[v]-1))
        E.update(product(range(cortesfila[-1]),range(z,z+w[v])));z+=w[v]
    d=Counter(min(a-x+b-y for a,b in U if a>=x and b>=y) for x,y in E)
    assert d==objetivo(L,p,w)


def main():
    rng=Random(5369)
    fan=[frozenset((i,(i+1)%7,(i+3)%7)) for i in range(7)]
    p=0;G=[l-{p} for l in fan if p in l]
    for w in ([1]*7,[1,2,3,4,5,6,7],[1<<i for i in range(7)]):
        ans,c=varios(G,fan,p,w)
        if ans:validar(ans,fan,p,w)
        print('fano',w,bool(ans),c)
    stats=Counter();ej=None
    for rep in range(400):
        n=rng.randrange(5,10);p=n;pts=list(range(n));rng.shuffle(pts)
        i=rng.randint(1,n-2);j=rng.randint(1,n-i-1)
        G=[frozenset(s) for s in (pts[:i],pts[i:i+j],pts[i+j:])]
        L=[{p,*g} for g in G if len(g)>=2]
        tri=list(product(*G));rng.shuffle(tri)
        for t in tri:
            if all(len(set(t)&r)<=1 for r in L):L.append(set(t))
        L=completo(n+1,L)
        w=[rng.randint(1,7) for _ in range(n)]+[2]
        sol,c=varios(G,L,p,w,15000)
        stats['casos']+=1
        if sol:
            stats['encontrados']+=1;validar(sol,L,p,w)
        elif sol is False:
            stats['negativos']+=1
            if ej is None:ej=(n,G,[l for l in L if len(l)>2],w)
        else:stats['interrumpidos']+=1
    print(stats);print('obstaculo',ej)

if __name__=='__main__':main()
