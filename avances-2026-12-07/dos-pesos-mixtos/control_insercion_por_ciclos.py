"""Circuitos exactos al restaurar aristas y al replicarlas. Python 3.10 o posterior."""

from collections import Counter
from functools import reduce
from itertools import combinations, product
from operator import xor

from control_ciclos_canonicos import (above, axes, cycles, elim, label, levels, masses,
                                      prune, rank, rays, simplex, simple)


def shift(v, c, a):
    return tuple(x+a*(i == c) for i,x in enumerate(v))


def check(S, E, C):
    h = len(S)
    n = sum(S[0])
    assert h == len(set(S)) and all(sum(v) == n and min(v) for v in S)
    assert all(set(row).intersection(E) for row in rays(S))
    assert len(C) == len(E)-h+1 and rank(C) == len(C)-1
    assert not reduce(xor, C)
    for x in C:
        assert x and x < (1 << len(E))
        assert not reduce(xor, ((1 << i) ^ (1 << j)
                                for k,(i,j,_) in enumerate(E) if x >> k & 1))
    for i,j,b in E:
        if j == h:
            assert b.count(0) == 1 and shift(S[i], b.index(0), -S[i][b.index(0)]) == b
        else:
            assert b == tuple(map(min, S[i], S[j]))
    B = [label(E,x) for x in C]
    M = sorted(n-sum(b) for b in B)
    assert sum(M) == n+sum(n-sum(b) for _,_,b in E)
    assert M == masses(S, E, n)
    return sum(not simple(E,x) for x in C)


def restore(S):
    h = len(S)
    n = sum(S[0])
    B = sorted({e for ray in rays(S) for e in ray})
    W = [e for e in B if not any(all(x>y for x,y in zip(v,e[2])) for v in S)]
    E = prune(W,h)
    C = []
    for u in levels(n):
        space = {}
        for x in C:
            if above(label(E,x),u):
                elim(space,x)
        for x in cycles(E,h,u):
            if elim(space,x):
                C.append(x)
    count = Counter(grafos=1, prohibidas=len(B)-len(W), repuestas=0,
                    no_simples=check(S,E,C))
    for e in W:
        if e in E:
            continue
        E.append(e)
        y = next(x for x in cycles(E,h,e[2]) if x.bit_length()==len(E))
        i = next(i for i,x in enumerate(C) if above(e[2],label(E,x)))
        C[i] ^= y
        C.append(y)
        count["repuestas"] += 1
        count["no_simples"] += check(S,E,C)
    for u in levels(n):
        assert any(all(x>y for x,y in zip(v,u)) for v in S) != any(
            above(u,label(E,x)) for x in C)
    return E,C,count


def lift(S,E,C,B,I,a):
    # I[j] indica el color de un inactivo y None designa a un activo.
    h = len(S)
    n = sum(S[0])
    A = [set().union(*(B[k] for k,(i,j,_) in enumerate(E) if v in (i,j)))
         for v in range(h)]
    L = sum(len(row)-1 for row in A)
    D = sum(len(row)-1 for row in B)
    assert I.count(None)+D == L+1
    for j,x in enumerate(C):
        if I[j] is not None:
            assert all(I[j] in B[k] for k in range(len(E)) if x>>k&1)
    for v in range(h):
        for c in A[v]:
            for i in axes:
                if i==c and len(A[v])>1:
                    continue
                assert any(c in B[E.index(e)] for e in list(rays(S))[3*v+i] if e in E)
    assert all(len(row)<=2 for row in B)
    for v,w in product(range(h),repeat=2):
        dec = [i for i in axes if S[v][i]>S[w][i]]
        inc = [i for i in axes if S[v][i]<S[w][i]]
        if len(dec)==1 and dec[0] in A[w]:
            if len(inc)==1:
                assert inc[0] not in A[v]
            else:
                assert len(A[v])==1
    names = [(i,c) for i in range(h) for c in sorted(A[i])]
    U = [shift(S[i],c,a) for i,c in names]
    tree = [(names.index((i,min(A[i]))),j,S[i]) for j,(i,c) in enumerate(names)
            if c != min(A[i])]
    F = tree[:]
    projected = [0]*len(C)
    helpers = []
    G = [n-sum(label(E,x)) for x,c in zip(C,I) if c is None]
    for k,(i,j,b) in enumerate(E):
        choices = sorted(B[k])
        G.extend([n-sum(b)]*(len(choices)-1))
        if j==h:
            assert b.index(0) not in B[k]
        bits = {}
        for c in choices:
            bits[c] = 1<<len(F)
            F.append((names.index((i,c)),len(U) if j==h else names.index((j,c)),shift(b,c,a)))
        active = [l for l,x in enumerate(C) if x>>k&1 and I[l] is None]
        rho = 0
        for l,x in enumerate(C):
            if x>>k&1 and I[l] is not None:
                projected[l] ^= bits[I[l]]
                rho ^= bits[I[l]]
        for l in active:
            bit = bits[choices[0]]
            if len(choices)>1 and l==active[-1] and rho==bit:
                bit = bits[choices[1]]
            projected[l] ^= bit
            rho ^= bit
        if len(choices)>1:
            assert rho
            pairs = [u^v for u,v in combinations(bits.values(),2)]
            helpers.extend(x for x in pairs if len(pairs)==1 or x!=rho)
    Y = []
    for x in projected+helpers:
        boundary = reduce(xor, ((1<<i) ^ (1<<j) for k,(i,j,b) in enumerate(F) if x>>k&1))
        for k,(i,j,_) in enumerate(tree):
            if boundary >> j & 1:
                x ^= 1<<k
                boundary ^= (1<<i) ^ (1<<j)
        assert not boundary
        Y.append(x)
    nonsimple = check(U,F,Y)
    assert sum(G)==n
    diff = Counter({0:L,n:1,n+a:-1})
    diff.update(g+a for g in G)
    diff.subtract(G)
    diff[a] -= L
    from control_ciclos_canonicos import series
    diff.update(series(S,n))
    assert diff == series(U,n+a)
    return sorted(G), sorted(U), nonsimple


def try_colors(S,E,C):
    h = len(S)
    count = Counter()
    choices = []
    for _,j,b in E:
        A = [i for i in axes if j<h or b[i]]
        choices.append([set(row) for t in range(1,len(A)+1) for row in combinations(A,t)])
    R = [[E.index(e) for e in row if e in E] for row in rays(S)]
    for B in product(*choices):
        k = 1-sum(len(row)-1 for row in B)
        for v in range(h):
            A = set.union(*(B[l] for l,e in enumerate(E) if v in e[:2]))
            if any(not any(c in B[l] for l in R[3*v+i]) for c in A for i in axes
                   if c!=i or len(A)==1):
                break
            k += len(A)-1
        else:
            if k<0 or k>len(C):
                continue
            opts = [sorted(set.intersection(*(B[l] for l in range(len(E)) if x>>l&1)))
                    for x in C]
            for act in combinations(range(len(C)),k):
                for I in product(*[[None] if i in act else a for i,a in enumerate(opts)]):
                    par = True
                    for l,row in enumerate(B):
                        if len(row)==1:
                            continue
                        used = [c for x,c in zip(C,I) if x>>l&1]
                        if None not in used and not any(used.count(c)%2 for c in row):
                            par = False
                    if par:
                        G,U,z = lift(S,E,C,B,I,2)
                        count["admisibles"] += 1
                        count["no_simples"] += z
                        count["tres_replicas"] += int(any(len(row)==3 for row in B))
    return count


def family(a,b,c,d,p,x,q,f,extra=False):
    t,u = a+b,c+d
    m,T = len(p),sum(p)
    def sites(p):
        T = sum(p)
        return [(a,b,u+T+x),(c,t+T+x,d)]+[
            (x,t+sum(p[:i]),u+sum(p[i:])) for i in range(len(p)+1)]
    S = sites(p)
    h = len(S)
    E,B,C = [],[],[]
    def exit_(i,j,color):
        E.append((i,h,shift(S[i],j,-S[i][j])))
        B.append(set(color))
        return 1<<(len(E)-1)
    def link(i,j,color):
        E.append((i,j,tuple(map(min,S[i],S[j]))))
        B.append({color})
        return 1<<(len(E)-1)
    v1,v2,w1,w3 = exit_(0,0,[2]),exit_(0,1,[2]),exit_(1,0,[1]),exit_(1,2,[1])
    u1,r = link(0,2,2),link(1,m+2,1)
    left,right = exit_(2,1,[2]),exit_(m+2,2,[1])
    X = [exit_(i+2,0,[1,2] if i==q else [2 if i<q else 1]) for i in range(m+1)]
    F = [link(i+2,i+3,2 if i<q else 1) for i in range(m)]
    C = [v1^v2,w1^w3,v1^u1^X[0],v2^u1^left,w1^r^X[m],w3^r^right]
    C.extend(X[i]^F[i]^X[i+1] for i in range(m))
    C.append(left^right^sum(F))
    I = [2,1,2,2,1,1]+[2 if i<q else 1 for i in range(m)]+[None]
    assert check(S,E,C)==0
    n = t+u+T+x
    assert sorted(n-sum(label(E,z)) for z in C) == sorted([t,u,n-x]+[x+y for y in [a,b,c,d]+p])
    if extra:
        assert m==q and m>=3
        for i,j in combinations(range(m+1),2):
            if j==i+1:
                continue
            Q = link(i+2,j+2,2)^sum(F[i:j])
            C[-1] ^= Q
            C.insert(-1,Q)
            I.insert(-1,2)
        for v in (2,m+2):
            assert sum(v in e[:2] and (C[-1]>>l&1) for l,e in enumerate(E))==m+m%2
        assert not simple(E,C[-1]) and check(S,E,C)==1
    G,U,non_simple = lift(S,E,C,B,I,f)
    if extra:
        assert non_simple>0
    assert G==sorted([x,n-x]) and U==sorted(sites(p[:q]+[f]+p[q:]))
    assert all(max(v[i] for v in S)>x or max(v[j] for v in S)>n-x
               for i in axes for j in axes if i!=j)


if __name__=="__main__":
    for n in range(3,6):
        pts = [v for v in simplex(n) if min(v)]
        stats,colors = Counter(),Counter()
        for k in range(1,len(pts)+1):
            for S in combinations(pts,k):
                E,C,data = restore(S)
                stats.update(data)
                if k<=2:
                    colors.update(try_colors(S,E,C))
        print(n,sorted(stats.items()),sorted(colors.items()),flush=True)
    examples = 0
    for a,b,c,d in product((1,2),repeat=4):
        for m in range(4):
            for p in product((1,2),repeat=m):
                for q in range(m+1):
                    family(a,b,c,d,list(p),1+max(a+b,c+d),q,3)
                    examples += 1
    print("Familia de una recta y un punto exterior",examples)
    for m in range(3,9):
        family(1,2,2,1,[1+i%3 for i in range(m)],4,m,5,True)
    print("Seis inserciones en ciclos activos no simples.")
