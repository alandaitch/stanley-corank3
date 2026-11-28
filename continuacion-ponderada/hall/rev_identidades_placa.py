"""Comprueba identidades primitivas por multiconjuntos y perfiles de máscaras izquierdas."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement as cwr


def subs(a):
    x={0}
    for i in a:x|={j+i for j in x}
    return x-{0,sum(a)}


def primitive(M):
    allsubs={}
    for n in range(1,2*M):
        for a in cwr(range(1,M+1),n):
            if sum(a)<=M*M:allsubs.setdefault(sum(a),[]).append((a,subs(a)))
    for k,parts in allsubs.items():
        for i,(a,X) in enumerate(parts):
            for b,Y in parts[i:]:
                if len(a)+len(b)<=max(a)+max(b) and not X&Y:yield a,b


def profiles(size,M):
    got=set()
    for mask in range(1<<size):
        bins=Counter()
        for z in range(size):
            left=[k-z for k in range(z,size) if mask>>k&1]
            bins[min([size-z]+left)]+=1
            bins[size-1-z]+=1
        a=tuple(bins[j-1]-bins[j] for j in range(2,M+1))
        if max(bins)<=M-1 and all(t>=0 for t in a):got.add(a)
    return got


def cover(g,M):
    gs=[(s,c) for s in range(1,M+1) for c in profiles(s,M)]
    @lru_cache(None)
    def rec(k,need):
        if k==0:return need==tuple([0]*(M-1))
        for s,c in gs:
            if s<=k and all(a>=v for a,v in zip(need,c)) and rec(k-s,tuple(a-v for a,v in zip(need,c))):return True
        return False
    return rec(sum(g)//2,tuple(g.count(i) for i in range(2,M+1)))


if __name__=='__main__':
    stats=Counter()
    for a,b in primitive(5):
        assert cover(a+b,5);stats[max(a+b)]+=1
    print('Primitivas por máximo:',dict(sorted(stats.items())),'total',sum(stats.values()))
    E=[(i,j) for i in range(6) for j in range(9) if i%3!=j%3]
    g=[sum(x==i for x,y in E) for i in range(6)]+[sum(y==j for x,y in E) for j in range(9)]
    assert len(E)==36 and g.count(6)==6 and g.count(4)==9 and not cover(g,6)
    print('Grilla racional 6×9 adelgazada:',len(E),'puntos, 6 rectas de seis y 9 de cuatro; placa imposible.')
