"""Comprueba las transiciones del autómata contra divisibilidad directa y geometrías auténticas."""
from collections import Counter
from itertools import permutations, combinations
from math import comb
from random import Random

ORDERS = tuple(permutations(range(3)))

def slots(degree, median, missing):
    result = {}
    for perm in ORDERS:
        for small in range(sum(missing)):
            vals = (small, median, degree-small-median)
            x = [0, 0, 0]
            for i, val in zip(perm, vals):
                x[i] = val
            if tuple(sorted(range(3), key=lambda i: (x[i], i))) != perm:
                continue
            if min(x) < 0 or all(v >= b for v, b in zip(x, missing)):
                continue
            result[(perm, small)] = tuple(x)
    return result

def transitions(D, C, missing, t):
    layers=[slots(D-j,t,missing) for j in range(C+1)]
    at_next=[slots(D-j,t+1,missing) for j in range(C)]
    edges=[]
    for j in range(1,C+1):
        neighbors={x:(0,s) for s,x in layers[j-1].items()}
        neighbors.update({x:(1,s) for s,x in at_next[j-1].items()})
        relation=[]
        for s,x in layers[j].items():
            for axis in range(3):
                y=tuple(v+(i==axis) for i,v in enumerate(x))
                if y in neighbors:relation.append((s,*neighbors[y]))
                else:assert all(v>=b for v,b in zip(y,missing))
        edges.append(tuple(relation))
    return tuple(tuple(layer) for layer in layers),tuple(edges)

def check_windows(r, stats):
    for _ in range(32):
        k=r.randint(1,7);p=r.randrange(k+1);q=r.randrange(k+1-p);missing=(p,q,k-p-q)
        C=r.randrange(2,8);B=2*(k+C+3);D=6*B+r.randrange(12)
        for d in [D,D+2]:
            mask=set()
            for t in range(d//2+1):
                for x in slots(d,t,missing).values():
                    if r.randrange(4):mask.add(x)
            shadows=mask
            for j in range(1,C+1):
                nxt=set()
                for t in range(d//2+1):
                    vals,edges=transitions(d,C,missing,t)
                    prev=[slots(d-j+1,t+h,missing) for h in (0,1)]
                    curr=slots(d-j,t,missing)
                    nxt.update(curr[s] for s,h,v in edges[j-1] if prev[h][v] in shadows)
                direct={tuple(v-(i==axis) for i,v in enumerate(x)) for x in shadows
                        for axis in range(3) if x[axis]}
                assert nxt==direct
                stats['sombras']+=len(nxt)
                shadows=nxt
        bulk=transitions(D,C,missing,B)
        for t in range(D//2+1):
            same_side=t if t<B else t+1 if t>D//2-B else None
            if same_side is None:assert transitions(D,C,missing,t)==bulk
            else:assert transitions(D,C,missing,t)==transitions(D+2,C,missing,same_side)
        stats['fronteras']+=1

def complete(m,long):
    pairs=set(combinations(range(m),2));lines=[]
    for L in long:
        ps=set(combinations(sorted(L),2))
        assert ps<=pairs
        pairs-=ps;lines.append(tuple(L))
    return lines+sorted(pairs)

def high(lines,w,C):
    n=sum(w);k=n-sum(w[i] for i in lines[0])
    nums=Counter({0:1});degrees=Counter()
    for L in lines:
        nums[n-sum(w[i] for i in L)]-=1
        degrees.update(L)
    for i in range(len(w)):nums[n-w[i]]+=degrees[i]-1
    def cf(d):return sum(v*comb(d-a+2,2) for a,v in nums.items() if a<=d)
    d=n-3-C
    assert all(cf(i)==comb(i+2,2)-(comb(i-k+2,2) if i>=k else 0) for i in range(d+1))
    return tuple(cf(n-3-j) for j in range(C+1))

def check_lines(r,stats):
    for _ in range(80):
        m=r.randrange(2,6);v=r.randrange(2,9)
        weights=[r.randrange(1,5) for i in range(m+v)]
        nongeneric=[tuple(range(v))] if v>=3 else []
        taken=set(combinations(range(v),2));A=set(range(v))
        for j in range(16):
            L=tuple(sorted(r.sample(range(m+v),r.choice((3,3,4)))))
            ps=set(combinations(L,2))
            if len(set(L)&A)<=1 and ps.isdisjoint(taken):
                nongeneric.append(L);taken|=ps
        others=[L for L in nongeneric if not set(L)<=A]
        k=sum(weights[v:]);C=k+4
        def profile(extras):
            side=tuple(range(v))+tuple(range(v+m,v+m+len(extras)))
            ls=complete(v+m+len(extras),[side]+others)
            return high(ls,weights+extras,C)
        base=[1]*18
        f=profile(base);vec=[]
        for a in range(1,5):
            g=profile(base+[a])
            vec.append(tuple(z-y for y,z in zip(f,g)))
        ext=[r.randint(1,4) for j in range(r.randrange(3,15))]
        assert profile(base+ext)==tuple(val+sum(vec[a-1][j] for a in ext) for j,val in enumerate(f))
        stats['geometrias']+=1

if __name__=='__main__':
    r=Random(69017);st=Counter()
    check_lines(r,st);check_windows(r,st);print(dict(st))
