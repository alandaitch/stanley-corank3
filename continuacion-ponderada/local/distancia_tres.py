"""Construye ambos órdenes de una vuelta alternante con guardas a distancia tres."""
from itertools import permutations
from random import Random
from collections import Counter


def dominated(a,b,w):
    lhs=sorted((w[v] for v in a),reverse=True)
    rhs=sorted((w[v] for v in b),reverse=True)
    return len(lhs)<=len(rhs) and all(x<=y for x,y in zip(lhs,rhs))


def verify(w,order,cuts,margin):
    n=len(w);assert len(set(order))==len(order)==n-2
    assert set(order).isdisjoint(margin) and w[order[0]]==max(w[x] for x in order)
    for c in range(2):
        prev=set()
        for j,s in enumerate(cuts[c]):
            d=s-prev
            assert prev<=s and len(d)==2 and any({t,(t+1)%n}==d and t%2==c for t in d)
            assert dominated(order[:2*j+2],s,w) and dominated(s,order[:2*j+1]+[margin[c]],w)
            prev=s


def force(w):
    n=len(w);short=[1,2];long=list(range(4,n))
    if w[1]>w[2]:short.reverse();long.reverse()
    X=set(short+long);dirs=[0,1] if short[0]==1 else [1,0]
    # El color de la arista que toca el primer punto corto es siempre cero.
    margin=[0,3] if short[0]==1 else [3,0]
    K=set();order=[];cuts=[[],[]];x,y=short[0],long[0]
    shifts=[[x,y]]+[long[i:i+2] for i in range(1,len(long)-1,2)]+[[short[1],long[-1]]]
    for j,add in enumerate(shifts):
        F=max(X-K,key=w.__getitem__)
        pre=K|{F}
        order.extend(pre-set(order))
        for c,z in enumerate([x,y]):cuts[c].append(K|{z,margin[c]})
        after=K|set(add)
        if X-after:after=after|{max(X-after,key=w.__getitem__)}
        order.append(min(after-pre,key=w.__getitem__))
        K.update(add)
        if j==0:x,y=long[1],short[1]
        elif j+1<len(shifts):x=long[2*j+1]
    return order,cuts,margin


def candidate_tail(w,l,r,early,cuts):
    n=len(w);K=set(range(l,r+1));others=set(range(n))-K-{0,3}
    assert len(others)==5
    for margin in ((0,3),(3,0)):
        opts=[]
        for c in range(2):
            if not all(dominated(s,early[:2*j+1]+[margin[c]],w) for j,s in enumerate(cuts[c])):
                opts.append([]);continue
            other_groups=[{v,(v+1)%n} for v in range(c,n,2) if v not in cuts[c][-1] and (v+1)%n not in cuts[c][-1]]
            alt=[]
            for edges in permutations(other_groups):
                new=[set(cuts[c][-1])]
                for e in edges[:-1]:new.append(new[-1]|e)
                alt.append(new)
            opts.append(alt)
        if not all(opts):continue
        for tail in permutations(others):
            word=early+list(tail);chosen=[]
            for c in range(2):
                good=None
                for candidate in opts[c]:
                    levels=cuts[c][:-1]+candidate
                    if all(dominated(word[:2*j+2],s,w) and dominated(s,word[:2*j+1]+[margin[c]],w)
                           for j,s in enumerate(levels)):
                        good=levels;break
                chosen.append(good)
            if all(chosen):return word,chosen,margin
    return None


def sweep(w,f):
    n=len(w);todo=[(f,f,[f],[[],[]])];seen=set()
    while todo:
        l,r,word,past=todo.pop()
        if (l,r) in seen:continue
        seen.add((l,r));K=set(range(l,r+1));x,y=l-1,(r+1)%n
        by={x%2:x,r%2:y};cuts=[past[c]+[K|{by[c]}] for c in range(2)]
        b=l-4;e=n-1-r
        if b+e==3:
            answer=candidate_tail(w,l,r,word,cuts)
            if answer:return answer
            continue
        shifts=[]
        if b and e:shifts.append((l-1,r+1,[x,y]))
        if b>=2:shifts.append((l-2,r,[x,x-1]))
        if e>=2:shifts.append((l,r+2,[y,y+1]))
        for lo,hi,pts in shifts:
            z=sorted(pts,key=w.__getitem__)
            if w[z[0]]<=min(w[x],w[y]):
                todo.append((lo,hi,word+z,cuts))
    return None


if __name__=='__main__':
    rng=Random(1920);stats=Counter()
    for n in range(6,38,2):
        for k in range(24):
            # Los extremos comparten el círculo. Se alterna el lado de la guarda mayor.
            guards=[n,n-1];rng.shuffle(guards);low=list(range(1,n-1));rng.shuffle(low)
            w=[guards.pop() if i in (0,3) else low.pop() for i in range(n)]
            f=w.index(n-2);T=max(w[1:3])
            if all(min(w[j:j+2])<=T for j in range(5,n-1,2)):
                answer=force(w);stats['guardas_iniciales']+=1
            else:
                answer=sweep(w,f);stats['barridos']+=1
            assert answer
            verify(w,*answer);stats['cortes']+=n-2
    print(dict(stats))
