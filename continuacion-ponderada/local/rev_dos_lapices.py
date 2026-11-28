"""Construye primero las incidencias. Deriva después cada pared desde sus puntos existentes."""
from random import Random
from itertools import accumulate
from collections import Counter
from rev_lapiz_transversal import verification

def example(rng,stats):
    p,q=sorted((rng.randint(1,11),rng.randint(1,11)),reverse=True);wt=[p,q];lines=[];steps=[]
    def new():
        v=len(wt);wt.append(rng.randint(max(1,p-q),max(1,p-q)+5));return v
    for _ in range(rng.randrange(1,4)):
        length=rng.randint(1,6);first=rng.randrange(2)
        joint=[new() for _ in range(length-1)]
        private=[[new() for _ in range(rng.randint(1 if j in (0,length-1) else 0,4))] for j in range(length)]
        if length==1 and len(private[0])==1:private[0].append(new())
        for j in range(length):
            k=(first+j)%2;f={k,*private[j]}
            if j:f.add(joint[j-1])
            if j+1<length:f.add(joint[j])
            lines.append(f)
            for z,x in enumerate(private[j]):
                initial=j==0 and z==0 and k==1
                steps.append((0 if initial else k,x,initial))
            if j+1<length:steps.append((k,joint[j],True))
            else:steps.append(('end',None,None))
    for _ in range(rng.randrange(3)):steps.extend([(0,new(),False),('end',None,None)])
    present={0,1};orders=[[0,1],[1,0]];active=[{0},{1}];boxes=[]
    def staircase(k):
        g=[active[k]]+[{v} for v in orders[k] if v not in active[k]]
        weights=[sum(wt[i] for i in f) for f in g];W=sum(weights)
        return [(c,W-c) for c in list(accumulate(weights))[:-1]]
    for k,x,switch in steps:
        if k=='end':active=[{0},{1}];continue
        j=1-k;old=sum(wt[t] for t in present);cs=staircase(k)
        assert active[j]=={j} and sum(wt[i] for i in active[k])>=wt[j]
        groups=[active[k]]+[{v} for v in present-active[k]]
        known=[f&present for f in lines if x in f and f&present]
        extra=present-set.union(set(),*known);known+=[{v} for v in extra]
        assert set(map(frozenset,known))==set(map(frozenset,groups))
        assert all(any(A[j]<=c and A[2]<=z for c,z in cs) for A in boxes)
        d=wt[x];boxes=[tuple(v+(d if i==k else 0) for i,v in enumerate(A)) for A in boxes]
        boxes.extend((d,c,z) if k==0 else (c,d,z) for c,z in cs)
        orders[k].insert(1,x);orders[j].insert(1,x);active[k].add(x)
        if switch:active[j].add(x);active[k]={k}
        present.add(x)
        for b in (0,1):
            assert all(any(A[1-b]<=c and A[2]<=z for c,z in staircase(b)) for A in boxes)
        stats['pasos']+=1
    assert len(present)==len(wt)
    verification(wt,lines,boxes,stats);stats['sistemas']+=1
if __name__=='__main__':
 rng=Random(7415);s=Counter()
 for _ in range(145):example(rng,s)
 print(dict(s))
