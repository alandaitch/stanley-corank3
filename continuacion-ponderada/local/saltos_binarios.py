"""Extensiones binarias en sistemas triples, con búsqueda sobre composiciones de cada contracción."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,accumulate
from random import Random
from math import comb

def binary_space(dim):
    # Geometría lineal truncada sobre F2. La simplificación tiene rango tres.
    n=(1<<dim)-1
    blocks={frozenset((i,j,(i+1^j+1)-1)) for i,j in combinations(range(n),2)}
    assert all(len(t)==3 for t in blocks)
    return n,blocks

def order_for(prev,sizes):
    W=sum(sizes)
    oldcuts=set(list(accumulate(prev))[:-1])
    @lru_cache(None)
    def go(c,remaining):
        if not sum(remaining):return ()
        for size in (4,2,3,1):
            if remaining[size-1]==0 or (size==4 and c+1 in oldcuts):continue
            v=list(remaining);v[size-1]-=1
            ans=go(c+size,tuple(v))
            if ans is not None:return (size,)+ans
        return None
    order=go(0,tuple(sizes.count(i) for i in range(1,5)))
    if order:
        cuts=list(accumulate(order))[:-1]
        assert all(any(c<=t<=c+2 for t in cuts) for c in oldcuts)
    return order,go.cache_info().currsize

def groups(blocks,p,old,w):
    gs={frozenset(B&old) for B in blocks if p in B and B&old}
    isolated=old-set().union(*gs)
    gs.update(frozenset({u}) for u in isolated)
    return [sum(w[u] for u in G) for G in gs]

def run(n,L,H,rng,shuffle_old=False):
    if not H:return None
    old=set(range(n))-set(H)
    if len(old)<3 or any(old<=b for b in L):return None
    w=[2 if x in H else 1 for x in range(n)]
    prev=None; examples=[];total=0
    for p in H:
        v=groups(L,p,old,w)
        if prev is None:
            seq=sorted(v,reverse=True)
        else:
            if shuffle_old:rng.shuffle(prev)
            seq,c=order_for(prev,v);total+=c
            if not seq: return False,(old-{y},y,p,prev,sorted(v),examples),total
        examples.append((p,tuple(seq)));prev=list(seq);old.add(p);y=p
    return True,examples,total

def main():
    rng=Random(270914);st=Counter();example=None
    for dim in [3,4,5,6]:
        n,L=binary_space(dim)
        for shuffle in [False,True]:
            for _ in range(1200):
                t=rng.randrange(1,n-2)
                H=rng.sample(range(n),t)
                re=run(n,L,H,rng,shuffle)
                if re is None:continue
                st['sistemas']+=1;st['fallos']+=not re[0]
                if not re[0] and not example:example=(dim,H,shuffle,re[1]);print('FALLO',example,flush=True)
    print(dict(st))
if __name__=='__main__':main()
