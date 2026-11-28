"""Inserta vértices de secantes privadas dentro de un orden de pesos prescrito."""
from itertools import combinations,permutations
from random import Random
from functools import lru_cache
def acceptable(S,blocks,subset):
    processed={e for t,b in enumerate(blocks) if subset>>t&1 for e in b}
    return comparable(S,processed)
def comparable(S,processed):
    for i in range(len(S)-1):
        a,b=S[i:i+2];d=0
        for u in S[i+1:]:
            d+=int((a,u) in processed)-int((b,u) in processed)
            if not 0<=d<=1:return False
    return True
def validate(S,blocks):
    edges=set()
    for b in blocks:
        assert not edges&set(b);edges.update(b)
        assert comparable(S,edges),(S,blocks,b)
    assert edges==set(combinations(S,2))
def witness(S,double):
    blocks=[double]+[(e,) for e in combinations(S,2) if e not in double]
    @lru_cache(None)
    def search(mask):
        if mask==(1<<len(blocks))-1:return ()
        for j,b in enumerate(blocks):
            nm=mask|1<<j
            if nm!=mask and acceptable(S,blocks,nm):
                cont=search(nm)
                if cont is not None:return (b,)+cont
        return None
    return search(0)
def insert(S,blocks,v):
    past=[p for p in S if p<v];future=[p for p in S if p>v]
    if not future:
        return blocks+tuple(((p,v),) for p in reversed(past))
    x=future[0]
    assert not (past and any(any(e[0]==x for e in b) and any(e[0]==past[-1] for e in b) for b in blocks))
    out=[((p,v),) for p in past]+[((v,x),)]
    for b in blocks:
        out.append(b)
        for a,y in b:
            if a==x:out.append(((v,y),))
    return tuple(out)
def construct(n,double):
    # Los cuatro extremos y, a lo sumo, un exterior entre los comienzos de las dos aristas.
    S=sorted(set(v for e in double for v in e))
    u,v=sorted(e[0] for e in double)
    if S.index(v)==S.index(u)+1 and v-u>1:S.append(u+1);S.sort()
    blocks=witness(S,double);assert blocks is not None
    for j in range(n):
        if j not in S:blocks=insert(S,blocks,j);S=sorted(S+[j])
    return blocks
if __name__=='__main__':
    rng=Random(81991);cases=0
    for n in range(4,12):
        for v in combinations(range(n),4):
            a,b,c,d=v
            for p in [((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))]:
                blocks=construct(n,p);validate(list(range(n)),blocks);cases+=1
    for j in range(50):
        n=rng.randrange(12,31);v=sorted(rng.sample(range(n),4));a,b,c,d=v
        p=rng.choice([((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))])
        validate(list(range(n)),construct(n,p));cases+=1
    print('patrones y órdenes',cases,'máximo exterior',n)

def concatenate(X,orderX,Y,orderY):
    # Cada par cruzado constituye un bloque individual; todo X antecede en peso a Y.
    order=list(orderX);q=Y[0]
    order.extend(((x,q),) for x in reversed(X))
    for block in orderY:
        order.append(block)
        for u,y in block:
            if u==q:order.extend(((x,y),) for x in reversed(X))
    return tuple(order)
