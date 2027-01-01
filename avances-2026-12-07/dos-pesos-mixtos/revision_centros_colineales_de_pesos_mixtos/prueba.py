"""Geometrías efectivas y comparación por inclusión y exclusión de cajas."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product, accumulate
from functools import lru_cache


@lru_cache(None)
def partitions(n):
    if not n:
        return [()]
    lst=[]
    for P in partitions(n-1):
        lst.append(P+((n-1,),))
        for i,p in enumerate(P):
            lst.append(P[:i]+(p+(n-1,),)+P[i+1:])
    return lst


def profiles(s, weights):
    # Los exteriores llevan índices 0..s-1.
    seen=set()
    def visit(i, used, L, shape):
        if i == len(weights):
            if shape not in seen:
                seen.add(shape)
                yield L,shape
            return
        for P in partitions(s):
            M=tuple(sorted(map(len,P)))
            if i and weights[i]==weights[i-1] and M < shape[-1]:
                continue
            pairs={e for p in P for e in combinations(p,2)}
            if pairs & used:
                continue
            yield from visit(i+1,used|pairs,L+[p+(s+i,) for p in P],shape+(M,))
    return visit(0,set(),[],())


def geometry(s,weights,b,g,L):
    z=s+len(weights)
    W=[b]*s+list(weights)+[b]*g
    line=tuple(range(s,len(W)))
    lines=L+[line]
    used=Counter(pair for l in lines for pair in combinations(l,2))
    assert max(used.values())==1
    lines += [p for p in combinations(range(len(W)),2) if p not in used]
    # El cálculo de h se hace con los pesos completos.
    n=sum(W)
    U=Counter({0:1})
    for l in lines:
        U[n-sum(W[i] for i in l)]-=1
    for i,a in enumerate(W):
        U[n-a] += sum(i in l for l in lines)-1
    U[n]=-sum(U.values())
    delta=sum(c*(n-4-k) for k,c in U.items() if k<=n-5)
    return None if delta<0 else {k:c for k,c in U.items() if c}


def cuts(P):
    return list(accumulate(P))[:-1]


def arrange(s, rows):
    sizes=[k for p in rows for k in p]
    large=sorted(k for k in sizes if k>2)
    twos=sizes.count(2)
    if len(rows)>1:
        assert sum(large)+twos<=s
    out=[]
    for _ in rows:
        now=min(twos,(s-sum(large))//2)
        twos-=now
        P=[1]*(s-sum(large)-now*2)+[2]*now+large
        if out:
            # Subdividir en orden recorriendo la fila anterior.
            P=[]
            for k in out[-1]:
                take=min(now,k//2)
                P.extend([2]*take+[1]*(k-2*take))
                now-=take
            assert now==0
        large=[]
        out.append(P)
    assert Counter(k for P in out for k in P)==Counter(sizes)
    return out


def split(s,w,shape):
    if max(w)>=4:
        i=w.index(max(w))
        assert all(max(P)==1 for j,P in enumerate(shape) if i!=j)
        return [[(w[i],shape[i])],[(a,shape[j]) for j,a in enumerate(w) if j!=i]]
    out=[]
    for a in sorted(set(w)):
        rows=[P for x,P in zip(w,shape) if a==x]
        out.append([(a,P) for P in arrange(s,rows)])
    assert len(out)==2
    return out


def sites(s,b,g,chains):
    first=[cuts(([g] if g else [])+list(c[0][1])) for c in chains]
    d=s+g
    # Tomamos todos los maximales potenciales compatibles con las proyecciones.
    S=[]
    for x in range(1,d-1):
        for y in range(1,d-x):
            z=d-x-y
            if all(any(t<=c<=d-z for c in C) for t,C in zip((y,x),first)):
                S.append((b*x,b*y,b*z))
    n=b*d
    for axis,chain in enumerate(chains):
        for a,P in chain:
            cut=[n-b*s+b*j for j in [0]+cuts(P) if n-b*s+b*j>0]
            for p in S:
                assert any(p[1-axis]<=c and p[2]<=n-c for c in cut)
            shift=lambda p:tuple(v+a*(j==axis) for j,v in enumerate(p))
            S=[shift(p) for p in S]
            S.extend((c,a,n-c) if axis else (a,c,n-c) for c in cut)
            n+=a
    assert S and all(sum(q)==n for q in S)
    return S


def boxes(S):
    D=Counter()
    for q in S:
        changes=Counter({q:1})
        for p,v in D.items():
            changes[tuple(map(min,p,q))]-=v
        D.update(changes)
    U=Counter()
    for (x,y,z),v in D.items():
        for a in [0,x+y,x+z,y+z]:
            U[a]+=v
        for a in [x,y,z,x+y+z]:
            U[a]-=v
    return {k:v for k,v in U.items() if v}


def run():
    parts=0
    for s in range(1,11):
        shapes=sorted({tuple(sorted(map(len,P))) for P in partitions(s)})
        for P,Q in combinations_with_replacement(shapes,2):
            L=P+Q
            if sum(k for k in L if k>2)+L.count(2)<=s:
                arrange(s,[P,Q])
                parts+=1
    print('Pares redistribuidos',parts)
    total=Counter()
    for b in (2,3,4,7):
        values=(1,3,4,6) if b==2 else (1,2,4,6)
        for n in (3,4):
            for w in combinations_with_replacement([x for x in values if x!=b],n):
                if len(set(w))==1:
                    continue
                for s in range(1,5 if b<4 else 2):
                    for L,shape in profiles(s,w):
                        for g in (0,1,3):
                            U=geometry(s,w,b,g,L)
                            if U is None:
                                continue
                            assert sum(max(0,2*k-3) for P in shape for k in P)<2*s
                            chains=split(s,w,shape)
                            for c in [chains,chains[::-1]]:
                                S=sites(s,b,g,c)
                                assert boxes(S)==U,(s,w,b,g,shape,c)
                                total[b]+=1
    print('Verificaciones por peso exterior',sorted(total.items()))
    print('Total de comparaciones de numeradores',sum(total.values()))


if __name__=='__main__':
    run()
