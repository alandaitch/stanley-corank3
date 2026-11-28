"""Busca independientemente los subconjuntos de filas entre bloques viejos."""
from itertools import combinations
from collections import Counter
from random import Random

def profile(edges,k):
    return tuple(sum((i,j) in edges for j in range(i+1,k+1)) for i in range(k+1))

def ok(d):
    return all(x-y in (0,1) for x,y in zip(d,d[1:]))

def add(edges,remaining,k):
    result=[]
    while remaining:
        choices=[e for e in remaining if ok(profile(edges|{e},k))];assert choices
        step=min(choices);result.append({step});edges.add(step);remaining.remove(step)
    return result

def solve(old,k,block,v):
    if block is None:return old+[{(i,k)} for i in reversed(range(k))]
    left=set.union(set(),*old[:block]);B=old[block];known=(v,k)
    free=[(i,k) for i in range(k) if i!=v]
    for mask in range(1<<len(free)):
        subset={e for i,e in enumerate(free) if mask>>i&1}
        if ok(profile(left|subset,k)) and ok(profile(left|subset|B|{known},k)):break
    else:raise AssertionError(('cita',k,v,block))
    active=left.copy();pre=add(active,subset.copy(),k);active.update(B|{known})
    post=add(active,set(free)-subset,k)
    return old[:block]+pre+[B|{known}]+post+old[block+1:]

def invariants(schedule,n,r):
    active=set();weight=[r.randint(1,8)]+sorted([r.randint(1,24) for _ in range(n-1)],reverse=True);checks=0
    for block in schedule:
        assert len({i for e in block for i in e})==2*len(block) and active.isdisjoint(block)
        active|=block
        for k in range(n):assert ok(profile(active,k));checks+=k
        mass=[sum(weight[j] for j in range(i+1,n) if (i,j) in active) for i in range(n)]
        assert all(0<=u-v<=bound for u,v,bound in zip(mass,mass[1:],weight[1:]))
    assert active==set(combinations(range(n),2));return checks

def main():
    r=Random(4454);counts=Counter()
    for run in range(180):
        n=r.randint(5,13);seq=[];cites=0
        for k in range(1,n):
            pairs=[(ix,v) for ix,B in enumerate(seq) for v in range(k) if all(v not in e for e in B)]
            if pairs and r.randrange(7):
                ix,v=r.choice(pairs);seq=solve(seq,k,ix,v);cites+=1
            else:seq=solve(seq,k,None,None)
        counts.update(sistemas=1,citas=cites,desigualdades=invariants(seq,n,r))
    print(dict(counts))
if __name__=='__main__':main()
