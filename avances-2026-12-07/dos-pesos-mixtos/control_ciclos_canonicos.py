"""Filtros, ciclos fundamentales y momentos sobre F2. Python 3.10 o posterior."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product

axes = range(3)
zero = (0,0,0)


@lru_cache(None)
def simplex(n):
    return tuple((a,b,n-a-b) for a in range(n+1) for b in range(n-a+1))


@lru_cache(None)
def levels(n):
    return tuple(v for k in range(n,-1,-1) for v in simplex(k))


def above(a,b):
    return a[0]>=b[0] and a[1]>=b[1] and a[2]>=b[2]


def rays(S):
    for i,v in enumerate(S):
        for k in axes:
            b = tuple(t * (j!=k) for j,t in enumerate(v))
            options = [(i,len(S),b)]
            for j,w in enumerate(S):
                if i != j and above(w,b):
                    options.append((min(i,j),max(i,j),tuple(map(min,v,w))))
            yield sorted(options,key=lambda entry: -entry[2][k])


def elim(space,x):
    while x:
        k = x.bit_length()
        if k not in space:
            space[k] = x
            return True
        x ^= space[k]
    return False


def rank(vectors):
    space = {}
    for x in vectors:
        elim(space,x)
    return len(space)


def cycles(E,h,u=zero):
    # Inserte las aristas en un bosque. Cada cierre da el ciclo fundamental.
    roots = list(range(h+1))
    paths = [0]*(h+1)
    basis = []
    for r,(i,j,b) in enumerate(E):
        if not above(b,u):
            continue
        path = (1<<r) ^ paths[i] ^ paths[j]
        a,c = roots[i],roots[j]
        if a == c:
            basis.append(path)
            continue
        for v in range(h+1):
            if roots[v] == c:
                roots[v] = a
                paths[v] ^= path
    return basis


def prune(E,h):
    E = E[:]
    for j in range(len(E)-1,-1,-1):
        if any(x>>j&1 for x in cycles(E,h,E[j][2])):
            del E[j]
    return E


def label(E,x):
    selected = [b for r,(_,_,b) in enumerate(E) if x >> r & 1]
    return tuple(map(min,zip(*selected)))


def series(S,n):
    # Numerador invertido a partir de los monomios del ideal de orden.
    mon = {v for u in S for v in product(*(range(x) for x in u))}
    coeff = Counter()
    for v in mon:
        for j,k in enumerate((1,-3,3,-1)):
            coeff[n-3-sum(v)+j] += k
    return coeff


def masses(S,E,n):
    answer = series(S,n)
    answer[n]+=1
    answer[0]-=len(S)
    answer.update(n-sum(b) for a,c,b in E)
    assert min(answer.values())>=0
    return sorted(answer.elements())


def check(S,n,E,mode):
    h = len(S)
    assert len(cycles(E,h)) == len(E)-h
    for options in rays(S):
        assert any(opt in E and sum(opt[2])==sum(options[0][2]) for opt in options)
    Z = {}
    chosen = []
    for u in levels(n):
        basis = cycles(E,h,u)
        V = sum(above(v,u) for v in S)
        count = sum(above(b,u) for i,j,b in E)
        assert len(basis)==count-V+int(bool(V and min(u)))
        Z[u] = len(basis)
        subspace = {}
        for v,x in chosen:
            if above(v,u):
                elim(subspace,x)
        prev = len(subspace)
        for x in basis:
            if elim(subspace,x):
                chosen.append((u,x))
                assert label(E,x)==u
        D = sum((-1)**sum(q)*Z.get(tuple(a+b for a,b in zip(u,q)),0)
                for q in product((0,1),repeat=3))
        assert len(basis)-prev == D + (u==zero)
    r = len(E)-h
    assert len(chosen)==r+1
    expected = masses(S,E,n)
    assert sorted(n-sum(u) for u,x in chosen)==expected
    ordered = sorted((n-sum(u),x) for u,x in chosen)
    span,minimum = {},[]
    for m,x in ordered:
        if elim(span,x):
            minimum.append(m)
    assert len(minimum)==r
    short = max(n-sum(b) for i,j,b in E)<expected[-1]
    if mode=="nearest":
        assert short
    if short:
        assert minimum==expected[:-1]
    if mode=="pruned":
        assert not any(x>>j&1 for j,e in enumerate(E) for x in cycles(E,h,e[2]))
        assert rank(x for u,x in chosen)==r
        total = 0
        for _,x in chosen:
            total ^= x
        assert total==0
    return len(chosen),int(minimum!=expected[:-1])


def all_graphs(n):
    pts = [v for v in simplex(n) if min(v)]
    total = Counter()
    for size in range(1,len(pts)+1):
        for S in combinations(pts,size):
            A = list(rays(S))
            near = sorted({L[0] for L in A})
            dense = sorted({e for L in A for e in L})
            thin = prune(dense,len(S))
            for mode,E in (("nearest",near),("dense",dense),("pruned",thin)):
                count,miss = check(S,n,E,mode)
                total["generadores"]+=count
                total["omisiones"]+=miss
                total["grafos"]+=1
    print(n, "sitios no vacíos", 2**len(pts)-1, sorted(total.items()),flush=True)


def simple(E,x):
    deg = Counter()
    for r,(a,b,t) in enumerate(E):
        if x >> r & 1:
            deg.update((a,b))
    if not deg or max(deg.values())>2:
        return False
    selected = [e for r,e in enumerate(E) if x>>r&1]
    return len(cycles(selected,max(deg)))==1


def all_circuits(n):
    # Una a tres esquinas. Todos los grafos con una elección por descenso.
    total = Counter()
    pts = [v for v in simplex(n) if min(v)]
    for h in range(1, min(3,len(pts))+1):
        for S in combinations(pts,h):
            allowed = list(rays(S))
            for edges in sorted({tuple(sorted(set(selection))) for selection in product(*allowed)}):
                total["grafos"] += 1
                basis = cycles(edges,h)
                r = len(basis)
                all_cycles = [0]
                for x in basis:
                    all_cycles.extend([y^x for y in all_cycles])
                labels = {x:n-sum(label(edges,x)) for x in all_cycles if simple(edges,x)}
                costs = [n-sum(b) for _,_,b in edges]
                for B in combinations(sorted(labels),r):
                    last = 0
                    for x in B:
                        last ^= x
                    if last<=B[-1] or last not in labels or rank(B)<r:
                        continue
                    total["circuitos"]+=1
                    requested = sorted(labels[x] for x in B+(last,))
                    assert sum(requested)>=n+sum(costs)
                    if sum(requested)==n+sum(costs):
                        total["primer momento"]+=1
                        if sum(m*m for m in requested)==n*n+sum(d*d for d in costs):
                            total["ambos momentos"]+=1
                            assert masses(S,edges,n)==requested
                            for L in allowed:
                                assert any(e in edges and sum(e[2])==sum(L[0][2]) for e in L)
    print(n, sorted(total.items()), flush=True)


def example(a,b,c):
    d = a+b
    n = 2*d+c
    S = ((a,b,c+d),(d,d,c))
    E = [L[0] for L in rays(S)]
    assert len(set(E))==6
    selected = [(0,1),(0,2,3),(1,2,4),(3,5),(4,5)]
    C = [sum(1<<x for x in row) for row in selected]
    assert all(simple(E,x) for x in C)
    assert all(rank(row)==4 for row in combinations(C,4))
    assert [n-sum(label(E,x)) for x in C]==[d,d+a,d+b,d+c,d+c]
    assert sorted([d,d+a,d+b,d+c,d+c])==masses(S,E,n)


if __name__=="__main__":
    for n in range(3,7):
        all_graphs(n)
    S = [v for v in simplex(6) if min(v)]
    E = sorted({L[0] for L in rays(S)})
    E.append((S.index((1,1,4)),S.index((1,4,1)),(1,1,1)))
    assert check(S,6,E,"dense")[1]==1
    assert masses(S,E,6)==[2]*15+[3]
    print("Arista extra en U3,6. Falla exigir las quince masas menores.")
    for n in range(3,6):
        all_circuits(n)
    for a,b,c in product(range(1,7),repeat=3):
        example(a,b,c)
    print("216 ejemplos de dos sitios sin empate.")
