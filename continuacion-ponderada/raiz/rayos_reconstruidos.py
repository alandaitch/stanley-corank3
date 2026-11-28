"""Reconstruye todos los pisos y sus numeradores para el tablero perforado por los rayos."""
from collections import Counter
from itertools import accumulate,combinations
from math import comb
from random import Random
from tablero_rayos import data,allocate
from una_clase_doble import finish,affine

def check(lines,x,weight):
    board,target,rays,ls=data(lines,x);state,_,_,chains=allocate(board,target)
    if state!='ok':return False
    k=board[0];W=sum(rays);N=W+weight
    holes=[sum(max(0,r-u) for r in rays[1:]) for u in range(1,rays[1])]
    def sizes(s):
        tab={(0,0):weight+sum(h>=s for h in holes)}
        for j,chain in enumerate(chains):
            count=sum(a>=s for a in chain)
            if count:tab[(1,j)]=count+1
        return tab
    old=sizes(1)
    parts=[(key,val) for key,val in old.items()]
    parts.extend((None,1) for _ in range(N-1-sum(old.values())))
    hist=Counter();scaled=Counter();last_cuts=None
    b=4;Nscaled=b*W+weight
    for s in range(1,k+1):
        values=[v for _,v in parts];cuts=list(accumulate(values))[:-1];n=N-s
        assert cuts and sum(values)==n
        if last_cuts is not None:assert all(d in last_cuts or d+1 in last_cuts for d in cuts)
        last_cuts=set(cuts)
        # Coeficientes por piso, obtenidos de sus columnas en dos variables.
        start=0
        for stop in list(cuts)+[n]:
            if stop<n:
                base=s-1+start;A=stop-start;B=n-stop
                for key,sign in ((base,1),(base+A,-1),(base+B,-1),(base+A+B,1)):hist[key]+=sign
            start=stop
        # Dilatación de las dos regiones. Se compara el numerador en todas las coordenadas.
        target_cuts=[weight+b*(c-weight) for c in cuts];x0=0
        for c_scaled,c0 in zip(target_cuts,cuts):
            lengths=(c_scaled-x0,b*(n-c0),b);start_scaled=b*(s-1)+x0
            for mask in range(8):
                exp=start_scaled+sum(t for j,t in enumerate(lengths) if mask>>j&1)
                scaled[exp]+=(-1)**mask.bit_count()
            x0=c_scaled
        if s==k:continue
        new=sizes(s+1);changes=[i for i,(id,v) in enumerate(parts) if id is not None and new.get(id,1)<v]
        if changes:
            seq=[]
            for i,(id,v) in enumerate(parts):
                if i not in changes:seq.append((id,v));continue
                assert new.get(id,1)==v-1
                seq.append((id if id in new else None,v-1))
                if i!=changes[-1]:seq.append((None,1))
            parts=seq
        else:
            at=next(i for i,(id,v) in enumerate(parts) if id is None);parts.pop(at)
    h=list(accumulate(accumulate(hist[i] for i in range(N-2))))
    want=Counter({0:1});pts=set().union(*lines)
    for L in lines:want[N-len(L)-(weight-1)*(x in L)]-=1
    for v in pts:want[N-(weight if v==x else 1)]+=sum(v in L for L in lines)-1
    expected=list(accumulate(accumulate(accumulate(want[i] for i in range(N-2)))))
    assert expected==h
    genuine=Counter({0:1})
    for L in lines:genuine[Nscaled-sum(weight if v==x else b for v in L)]-=1
    for v in pts:genuine[Nscaled-(weight if v==x else b)]+=sum(v in L for L in lines)-1
    assert all(scaled[i]==genuine[i] for i in range(Nscaled-2))
    return sum(h)

def main():
    r=Random(31492787);stats=Counter()
    for typ in range(220):
        n=r.randint(5,43);sets=[];used=set()
        for z in range(2*n):
            L=tuple(sorted(r.sample(range(n),r.randint(3,min(n-1,10)))));es=set(combinations(L,2))
            if not used&es:sets.append(L);used|=es
        lines=finish(n,sets);p=r.randrange(n)
        for w in (1,r.randint(2,11),r.randint(20,90)):
            mon=check(lines,p,w);assert mon
            stats.update(ideales=1,monomios=mon)
    print(dict(stats))
if __name__=='__main__':main()
