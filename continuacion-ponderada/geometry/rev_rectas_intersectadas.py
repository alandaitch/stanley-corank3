"""Compara el núcleo rectangular y la escalera de una clase adicional."""
from itertools import accumulate,combinations
from collections import Counter
from random import Random
from nbc import href


def comprobar(m,n,rnd):
    a=list(range(m));b=list(range(m,m+n));d=m+n;p=d+1
    A=a+[d];B=b+[d];N=A+B+[p]
    w=[rnd.randrange(1,9) for _ in range(p+1)]
    X=sum(w[i] for i in a);Y=sum(w[i] for i in b)
    pairs=min(m,n,rnd.randint(0,m+n));u=a[:];v=b[:];rnd.shuffle(u);rnd.shuffle(v)
    triples=[{x,y,p} for x,y in zip(u[:pairs],v[:pairs])]
    F=[set(A),set(B)]+triples
    for t1,t2 in combinations(range(p+1),2):
        if not any({t1,t2}<=l for l in F):F.append({t1,t2})
    P=list(accumulate(w[i] for i in a));Q=list(accumulate(w[i] for i in b))
    ideal=set()
    for x0,x in zip([0]+P,P):
        for y0,y in zip([0]+Q,Q):
            z=w[d]+X-x+Y-y
            ideal.update((i,j,k) for i in range(x0,x) for j in range(y0,y) for k in range(z))
    qcore=href([l-{p} for l in F if p not in l],w[:-1])
    h=Counter(map(sum,ideal));assert qcore==[h[i] for i in range(len(qcore))]
    groups=[l-{p} for l in F if p in l and l!={p,d}]
    assert all(d not in g for g in groups)
    weights=[sum(w[j] for j in g) for g in groups]
    sub=next((k for k in range(1<<len(groups)) if abs(sum(x for j,x in enumerate(weights)
                  if k>>j&1)-Y)<=w[d]),None)
    if sub is None:return 0,len(ideal)
    before=[g for j,g in enumerate(groups) if sub>>j&1];after=[g for j,g in enumerate(groups) if not sub>>j&1]
    cut=sum(w[i] for g in before for i in g)
    seq=(before+[{d}]+after) if cut<Y else (before+after+[{d}])
    ds=list(accumulate(sum(w[i] for i in g) for g in seq));W=ds[-1]
    E={(i,j) for s in ds[:-1] for i in range(W-s) for j in range(s)}
    assert (X-1,Y-1) in E
    joined={(i,j,k+w[p]) for i,j,k in ideal}|{(i,j,k) for i,j in E for k in range(w[p])}
    H=Counter(map(sum,joined));exact=href(F,w)
    assert [H[i] for i in range(len(exact))]==exact and len(joined)==sum(exact)
    return 1,len(joined)

if __name__=='__main__':
    rng=Random(42193);n=0;tot=0
    for i in range(120):
        m=rng.randrange(1,6);j=rng.randrange(1,6)
        od,mu=comprobar(m,j,rng);n+=od;tot+=mu
    print('núcleos',120,'paredes con subsuma',n,'monomios comprobados',tot)
