"""Ensayo de EYPX mediante árboles explícitos. Python 3.10, sin dependencias."""
from itertools import product, permutations, combinations, accumulate, count
from collections import defaultdict, Counter
from fractions import Fraction

stats = Counter()
I = range(3)


def uniform(P, side):
    if len(P) == 1:
        return P[0]
    m = len(P)//2
    return {side: uniform(P[:m],side), (side+1)%3: uniform(P[m:],side)}


def root(*rows):
    return {i:uniform(P,i) for i,P in enumerate(rows)}


def lists(T):
    if type(T) is int:
        return [[T]]*3
    assert 2 <= len(T) <= 3 and set(T)<=set(I)
    subs = {i:lists(U) for i,U in T.items()}
    return [sum((subs[k][i] for k in ((i-1)%3,i,(i+1)%3) if k in T),[]) for i in I]


def verify(T, triples):
    if type(T) is int:
        assert not triples
        return [[T]]*3
    subs = {i:lists(U) for i,U in T.items()}
    owners = {p:i for i,rows in subs.items() for p in rows[0]}
    assert len(owners)==sum(len(rows[0]) for rows in subs.values())
    crossing,inside = [],defaultdict(list)
    for t in triples:
        assert len(set(t))==3
        sides = set(owners[x] for x in t)
        if len(sides)==1:
            inside[next(iter(sides))].append(t)
        else:
            assert len(sides)==3
            crossing.append([subs[i][i].index(next(x for x in t if owners[x]==i)) for i in I])
    assert anti(crossing)
    for i,U in T.items():
        verify(U,inside[i])
    return lists(T)


def anti(P):
    return all(min(d)<0<max(d) for u,v in combinations(P,2)
               for d in [[a-b for a,b in zip(u,v)]])


def replace(T,p,Q):
    if type(T) is int:
        return Q if T==p else T
    return {i:replace(U,p,Q) for i,U in T.items()}


def ladder(A,B,Z):
    r = len(Z)
    s = 2-r%2
    D,E = (B,A) if s==1 else (A,B)
    U = {0:uniform(Z[s+1:],0), 1:uniform(D[-1:s:-2],1), 2:uniform(D[-2:s-1:-2],2)}
    Y = {0:U, 1:uniform(E[-1:s:-2],1), 2:uniform(E[-2:s-1:-2],2)}
    X = uniform([A[0],B[0]],0) if s==1 else {
        2:uniform([A[0],B[0]],2), 0:uniform([B[1],A[1]],0), 1:Z[1]}
    return {0:X, 1:Y, 2:uniform([Z[s],Z[0]],2)}


# Una arista es (u,v,x,y), con etiquetas x,y vistas desde u,v.
def stars(edges):
    D = defaultdict(list)
    for u,v,x,y in edges:
        D[u].append(x)
        D[v].append(y)
    return D


def label_matrix(edges):
    V = sorted(stars(edges))
    cols = range(len(edges))
    M = [[Fraction(int(v in e[:2])) for e in edges] for v in V]
    pivots = []
    for j in cols:
        i = len(pivots)
        h = next((h for h in range(i,len(V)) if M[h][j]),None)
        if h is None:
            continue
        M[i],M[h] = M[h],M[i]
        M[i] = [x/M[i][j] for x in M[i]]
        for k in range(len(V)):
            if k!=i and M[k][j]:
                M[k] = [a-M[k][j]*b for a,b in zip(M[k],M[i])]
        pivots.append(j)
    free = [i for i in cols if i not in pivots]
    F = {e[2]: tuple(-M[pivots.index(i)][j] if i in pivots else int(i==j)
                     for j in free) for i,e in enumerate(edges)}
    return F,len(pivots)==len(V)


def core(edges):
    D = stars(edges)
    F,odd = label_matrix(edges)
    H = {frozenset([u,v]):x for u,v,x,y in edges}
    eq = defaultdict(list)
    twins = defaultdict(list)
    for x in F:
        eq[F[x]].append(x)
    for v in D:
        twins[tuple(sorted(F[x] for x in D[v]))].append(v)
    if odd:
        stats['núcleos no bipartitos'] += 1
        assert max(map(len,eq.values()))<=2
        assert all(frozenset(pair) in H for t in twins.values() for pair in combinations(t,2))
        if any(len(t)==3 for t in twins.values()):
            stats['con triángulo gemelo'] += 1
    else:
        stats['núcleos bipartitos'] += 1
    # Los vértices llegan con índices arbitrarios. Hallar una coloración.
    col,seen = {},defaultdict(set)
    def color(i):
        if i==len(edges):
            return True
        u,v,x,_ = edges[i]
        for c in I:
            if c not in seen[u] and c not in seen[v]:
                col[x] = c
                seen[u].add(c)
                seen[v].add(c)
                if color(i+1):
                    return True
                seen[u].remove(c)
                seen[v].remove(c)
        return False
    assert color(0)
    assert all(len({col[x] for x in e})==1 for e in eq.values())
    # Ensayamos todos los desempates. Si no sirven, reconstruimos la escalera.
    for order in product(*(permutations(eq[f]) for f in sorted(eq))):
        rows = [[x for group in order for x in group if col[x]==i] for i in I]
        indices = {x:k for row in rows for k,x in enumerate(row)}
        if anti([[indices[x] for x in sorted(D[v],key=col.get)] for v in D]):
            return root(*rows)
    assert odd and all(len(t)==2 for t in twins.values())
    groups = {v:t for t in twins.values() for v in t}
    r = len(groups)//2
    assert r>=3
    A,B,Z = [],[],[]
    v,w = next(iter(groups.values()))
    start = v,w
    prev = None
    while True:
        Z.append(H[frozenset((v,w))])
        nxt = next(t for t in groups if t!=w and t!=prev and frozenset([v,t]) in H)
        other = next(t for t in groups[nxt] if t!=nxt)
        A.append(H[frozenset([v,nxt])])
        B.append(H[frozenset([w,other])])
        v,w,prev = nxt,other,v
        if v in start:
            break
    assert len(A)==r and (v==start[0])==(r%2==1)
    stats['ciclos de comparaciones'] += 1
    return ladder(A,B,Z)

virtual = count(-1,-1)


def shore(edges):
    V = set(stars(edges))
    for k in range(2,len(V)//2+1,2):
        for s in combinations(sorted(V),k):
            S = set(s)
            if sum((u in S)!=(v in S) for u,v,x,y in edges)==2:
                return S


def two_points(edges,xy,T):
    x,y = xy
    a = [e[2:] for e in edges]
    assert len(a)==2 and any(p!=q for p,q in a)
    x_first = lists(T)[0].index(x)<lists(T)[0].index(y)
    return {0:T, **{i:uniform([p] if p==q else ([q,p] if x_first else [p,q]),i)
                    for i,(p,q) in enumerate(a,1)}}


def pasch_open(edges,uv,xy,T):
    u,v = uv
    x,y = xy
    H = {frozenset([a,b]):p for a,b,p,q in edges}
    w,t = sorted(set(stars(edges))-set(uv))
    a,b,z = H[frozenset([u,w])],H[frozenset([u,t])],H[frozenset([w,t])]
    aa,bb = H[frozenset([v,t])],H[frozenset([v,w])]
    row = lists(T)[0]
    if row.index(x)<row.index(y):
        x,y,a,aa,b,bb = y,x,aa,a,bb,b
    T = replace(T,y,uniform([y,z],0))
    return {0:T,1:uniform([a,aa],1),2:uniform([b,bb],2)}


def solve(edges):
    V = set(stars(edges))
    S = shore(edges)
    if S:
        stats['cortes'] += 1
        s_edges,r_edges,cut = [],[],[]
        for u,v,x,y in edges:
            if u in S and v in S:
                s_edges.append((u,v,x,y))
            elif u not in S and v not in S:
                r_edges.append((u,v,x,y))
            else:
                cut.append((u,v,x,y) if u in S else (v,u,y,x))
        (u,r,x,j),(v,t,y,k) = cut
        T = solve(r_edges+[(r,t,j,k)])
        for p,q in ((x,j),(y,k)):
            if p!=q:
                T = replace(T,q,uniform([p,q],0))
        if len(S)==2:
            stats['costa paralela'] += 1
            data = [(u,v,p,q) if a==u else (u,v,q,p) for a,b,p,q in s_edges]
            return two_points(data,(x,y),T)
        if len(S)==4 and all(p==q for a,b,p,q in s_edges):
            stats['costa de Pasch'] += 1
            return pasch_open(s_edges,(u,v),(x,y),T)
        h = next(virtual)
        return replace(solve(s_edges+[(u,v,h,h)]),h,T)
    if len(V)==2:
        u,v = sorted(V)
        e = [(u,v,x,y) if a==u else (u,v,y,x) for a,b,x,y in edges]
        e.sort(key=lambda f:f[2]==f[3])
        p,q = e[0][2:]
        return two_points(e[1:],(p,q),uniform([p] if p==q else [p,q],0))
    if len(V)==4:
        edge = next(e for e in edges if e[2]!=e[3])
        u,v,x,y = edge
        rest = [e for e in edges if e!=edge]
        T = pasch_open(rest,(u,v),(x,y),uniform([x,y],0))
    else:
        rest = edges
        T = core([(u,v,x,x) for u,v,x,y in edges])
    for u,v,x,y in rest:
        if x!=y:
            T = replace(T,x,uniform([x,y],0))
    return T


def test(edges):
    T = solve(edges)
    D = stars(edges)
    rows = verify(T,list(D.values()))
    assert all(sorted(row)==sorted({x for e in D.values() for x in e}) for row in rows)
    stats['árboles comprobados'] += 1


def match(vertices,used):
    if not vertices:
        yield []
        return
    u = min(vertices)
    for v in sorted(vertices-{u}):
        if (u,v) in used:
            continue
        for tail in match(vertices-{u,v},used):
            yield [(u,v)]+tail


def cubic(sizes):
    used = []
    n = 0
    for k in sizes:
        used += [(n+i,n+i+1) for i in range(k-1)]+[(n,n+k-1)]
        n += k
    for rest in match(set(range(n)),used):
        edges = used+rest
        seen = {0}
        for _ in range(n):
            for u,v in edges:
                if u in seen or v in seen:
                    seen.update((u,v))
        if len(seen)==n:
            yield [(u,v,j,j) for j,(u,v) in enumerate(edges)]


def extra():
    for n in range(2,11):
        pairs = [(2*j,2*j+1) for j in range(n)]
        parallel = [(u,v,j,j) for j,(u,v) in enumerate(pairs)]
        opened = [(u,v,n+j,2*n+j) for j,(u,v) in enumerate(pairs)]
        others = [(2*j+1,(2*j+2)%(2*n),3*n+j,3*n+j) for j in range(n)]
        test(parallel+opened+others)
    for n in range(3,51):
        A,B,Z = [list(range(n*i,n*(i+1))) for i in I]
        T = ladder(A,B,Z)
        t = [(H[j-1],H[j],Z[j]) for j in range(1,n) for H in (A,B)]
        t += [(A[-1],(A if n%2 else B)[0],Z[0]),(B[-1],(B if n%2 else A)[0],Z[0])]
        verify(T,t)
        stats['escaleras adicionales'] += 1

def pasch():
    T = [(0,1,2),(3,4,2),(3,1,5),(0,4,5)]
    words = [[],[[0]],[[0,1]],[[0],[2],[1]],[[0],[2,3],[1]],[[0,4],[2],[3,1]]]
    for W in product(range(1,5),repeat=6):
        if W[3]>W[4]:
            continue
        windows = [list(accumulate(sum(W[u] for u in b) for b in row)) for row in words]
        for i in range(1,5):
            for x in windows[i]:
                assert any(x<=y<=x+W[i] for y in windows[i+1])
        wanted,got = Counter(W),Counter()
        D = list(T)+[(u,v) for u,v in combinations(range(6),2)
                     if not any(u in t and v in t for t in T)]
        for t in D:
            wanted[sum(W[u] for u in t)] += 1
            wanted.subtract(W[u] for u in t)
        for i in range(1,6):
            for b in words[i]:
                d = sum(W[u] for u in b)
                got[d+W[i]] += 1
                if i>1:
                    got[d] -= 1
            got[W[i]] -= len(words[i])-1
        assert got==wanted
        stats['perfiles de Pasch'] += 1


def main():
    for sizes in ((4,),(6,),(8,),(4,4),(10,),(4,6)):
        for j,G in enumerate(cubic(sizes)):
            if sizes!=(4,):
                test(G)
            test([(u,v,x,(100+x if x%4==0 else x)) for u,v,x,y in G])
    extra()
    pasch()
    for k in sorted(stats):
        print(k,stats[k])
    print("Sin discrepancias.")


if __name__=='__main__':
    main()
