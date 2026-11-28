"""Valida las dos paredes laterales, también sin el cruce geométrico en el soporte."""
from itertools import accumulate,combinations,permutations
from collections import Counter
from random import Random
from nbc import href


def check(rng,c):
    m,n=rng.randint(2,5),rng.randint(2,5)
    aa=list(range(m));bb=list(range(m,m+n));p=m+n+int(c>0);d=p-1 if c else None
    V=set(range(p+1));wa=[rng.randint(1,10) for _ in aa];wb=[rng.randint(1,10) for _ in bb]
    w=wa+wb+([c] if c else [])+[rng.randint(1,7)]
    ax=sorted(aa,key=lambda j:-w[j]);by=sorted(bb,key=lambda j:-w[j]);X=sum(wa);Y=sum(wb)
    flats=[set(aa),set(bb)]
    if d is not None:flats[0].add(d);flats[1].add(d)
    rng.shuffle(aa);rng.shuffle(bb);r=rng.randint(0,min(m,n))
    flats.extend([{p,j,k} for j,k in zip(aa[:r],bb[:r])])
    for u,v in combinations(V,2):
        if not any({u,v}<=l for l in flats):flats.append({u,v})
    G=[sum(w[j] for j in l-{p}) for l in flats if p in l]
    P=list(accumulate(w[i] for i in ax));Q=list(accumulate(w[i] for i in by))
    core={(i,j,k) for lo,x in zip([0]+P,P) for i in range(lo,x)
          for lp,y in zip([0]+Q,Q) for j in range(lp,y) for k in range(c+X+Y-x-y)}
    h=Counter(map(sum,core));assert [h[i] for i in range(sum(w[:-1])-2)]==href([l for l in flats if p not in l],w[:-1])
    test=Counter()
    for axis,data,rad in ((0,Q,max(wa)),(1,P,max(wb))):
        choices=[G[h:]+G[:h] for h in range(len(G))]+[rng.sample(G,len(G)) for _ in range(50)]
        for seq in choices:
            cuts=list(accumulate(seq))[:-1]
            if not all(any(b<=v<=b+rad for v in cuts) for b in data):continue
            W=sum(G)
            E={(x,y) for b in cuts for x in range(b) for y in range(W-b)}
            projected={(i[1-axis],i[2]) for i in core}
            assert projected<=E
            test['vistas']+=1;break
    outer=[sum(w[q] for q in l-{p}) for l in flats if p in l and (d is None or d not in l)]
    if max(outer)>=min(X,Y):
        assert test['vistas']>0
        test['grande']+=1
    return test
if __name__=='__main__':
    rng=Random(538945)
    for c in (0,1,4,11):
        tot=Counter()
        for _ in range(25):tot+=check(rng,c)
        print('peso compartido',c,'núcleos',25,dict(tot),flush=True)
