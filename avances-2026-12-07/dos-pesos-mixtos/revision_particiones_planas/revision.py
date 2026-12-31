"""Control de PPLX por intersecciones de abiertos y rango de complementos."""
from bisect import bisect_right
from collections import Counter, defaultdict
from itertools import accumulate, combinations, product
from math import comb

I = range(3)
C = tuple((i, (i+1)%3, (i+2)%3) for i in I)
stats = Counter()


def geometric(piece, n):
    lo, hi = piece
    m = n-sum(lo)
    d = [lo[i]+m-hi[i] for i in I]
    assert min(lo) >= 0 and min(d) >= 0 and max(d) < m
    assert all(d[i]+d[j] <= m for i,j,k in C)
    corners = set()
    for i,j,k in C:
        for a,b in product((lo[j],hi[j]),(lo[k],hi[k])):
            u = n-a-b
            if lo[i] <= u <= hi[i]:
                corners.add(tuple({i:u,j:a,k:b}[v] for v in I))
    assert 3 <= len(corners) <= 6
    return m*m-sum(x*x for x in d), corners


def vertices(pieces, n):
    area, V = 0, set()
    for p in pieces:
        a,v = geometric(p,n)
        area += a
        V |= v
    assert area == n*n
    for (lo,hi),(l2,h2) in combinations(pieces,2):
        lower = [max(lo[i],l2[i]) for i in I]
        upper = [min(hi[i],h2[i]) for i in I]
        if all(x<y for x,y in zip(lower,upper)):
            assert not sum(lower) < n < sum(upper)
    lines = defaultdict(list)
    for v in V:
        for i,j,k in C:
            lines[i,v[i]].append(v[j])
    for l in lines.values():
        l.sort()
    for lo,hi in pieces:
        for i,j,k in C:
            a = lines[i,hi[i]]
            start = bisect_right(a,lo[j])
            stop = n-hi[i]-lo[k]
            assert start == len(a) or a[start] >= stop
    return V


def add(lo, offset):
    return tuple(c+d for c,d in zip(lo,offset))


def node(tree, A):
    # Índices 0,1,2. Una hoja se conoce por su lista de etiquetas.
    if type(tree) is list:
        s = sum(A[p] for p in tree)
        lists = [tree[i:]+tree[:i] for i in I]
        return lists, ([tree] if len(tree)>2 else []), [((0,0,0),(s,s,s))]
    children, selected = tree
    lines = []
    data = {i:node(t,A) for i,t in children.items()}
    B = [data[i][0][i] if i in data else [] for i in I]
    cuts = [list(accumulate((A[p] for p in axis),initial=0)) for axis in B]
    W = [u[-1] for u in cuts]
    n = sum(W)
    pieces = []
    for i,(ordr,short,parts) in data.items():
        lines += short
        v = tuple((n-W[i])*(j==i) for j in I)
        pieces += [(add(lo,v),add(hi,v)) for lo,hi in parts]
    def project(first,last):
        a = [cuts[i][first[i]] for i in I]
        b = [cuts[i][last[i]] for i in I]
        return (tuple(W[j]-b[j]+a[k] for i,j,k in C),
                tuple(W[j]-a[j]+b[k] for i,j,k in C))
    for t in selected:
        lines.append([B[i][t[i]] for i in I])
        pieces.append(project(t,[u+1 for u in t]))
    for i,j,k in C:
        for u,v in product(range(len(B[j])),range(len(B[k]))):
            if any(t[j]==u and t[k]==v for t in selected):
                continue
            ceiling = max([0]+[t[i]+1 for t in selected if t[j]>=u and t[k]>=v])
            low = {i:ceiling, j:u, k:v}
            pieces.append(project(low,{i:ceiling, j:u+1, k:v+1}))
    lists = [sum((data[d][0][i] for d in (k,i,j) if d in data),[]) for i,j,k in C]
    V = vertices(pieces,n)
    for i,j,k in C:
        side = set(accumulate((A[p] for p in lists[i]),initial=0))
        assert all(x[j] in side for x in V if not x[i])
    return lists, lines, pieces


def dual_h(A, triples):
    # Conteos de subconjuntos de cada tamaño y clausura plana.
    plane = frozenset(range(len(A)))
    lines = {}
    for t in triples:
        for p,q in combinations(t,2):
            pair = frozenset({p,q})
            assert pair not in lines
            lines[pair] = frozenset(t)
    dp = {(frozenset(),0):1}
    for p,w in enumerate(A):
        nxt = defaultdict(int,dp)
        for (S,k),v in dp.items():
            if p in S:
                T = S
            elif len(S)<2:
                pair = S|{p}
                T = lines.get(pair,pair)
            else:
                T = plane
            for j in range(1,w+1):
                nxt[T,k+j] += v*comb(w,j)
        dp = nxt
    n = sum(A)
    r = n-3
    f = [dp[plane,n-j] for j in range(r+1)]
    return [sum((-1)**(i-j)*comb(r-j,i-j)*f[j] for j in range(i+1))
            for i in range(r+1)]


def verify(tree,A,expected=None):
    lists, lines, pieces = node(tree,A)
    n = sum(A)
    if expected is not None:
        assert len(lines) == expected
    assert all(sorted(l)==list(range(len(A))) for l in lists)
    sites = [v for v in vertices(pieces,n) if min(v)>0]
    stats['ensayos'] += 1
    stats['sitios'] += len(sites)
    assert sites
    divisors = set()
    for u,v,w in sites:
        divisors.update(product(range(u),range(v),range(w)))
    h = Counter(map(sum,divisors))
    assert dual_h(A,lines) == [h[i] for i in range(n-2)]


def antichains(T):
    yield ()
    while T:
        t,*T = T
        for ts in antichains([s for s in T if any(y<x for x,y in zip(t,s))]):
            yield (t,)+ts


def group(points,s,mode):
    if mode==0 or len(points)==1:
        return points
    if mode==1 or len(points)==2:
        # Prescribe primero el eje s. Alterna los hijos disponibles.
        return ({(s-1)%3:[points[0]],(s+1)%3:group(points[1:],s,mode)},())
    return ({s:[points[0]],(s+1)%3:[points[1]],
             (s+2)%3:group(points[2:],s,mode)},((0,0,0),))


def complete(start,r):
    if not r:
        return [start]
    s = 3**(r-1)
    return ({i:complete(start+i*s,r-1) for i in I},
            tuple(t for t in product(range(s),repeat=3) if 2*sum(t)==3*(s-1)))


def main():
    for sizes in [(2,2,2),(2,2,3),(2,3,3),(2,3,4),(3,3,3)]:
        n = sum(sizes)
        T = list(product(*(range(s) for s in sizes)))
        for count,ts in enumerate(antichains(T),1):
            mode = count%3
            P = {i:group(list(range(sum(sizes[:i]),sum(sizes[:i+1]))),
                         i,mode) for i in I}
            A = [1+(count*(p+1)+2*p+p*p)%4 for p in range(n)]
            verify((P,ts),A)
        print(sizes,count)
    for r in (2,3):
        m = 3**r
        verify(complete(0,r),[1+(p*p+1)%3 for p in range(m)],(m*m-1)//8)
        print('Árbol de',m,'puntos.')
    for m in range(1,50):
        t = 3*(m-1)//2
        assert sum(0<=t-i-j<m for i,j in product(range(m),repeat=2)) == (3*m*m+3)//4
    print(dict(stats))
    print('Sin discrepancias.')


if __name__ == '__main__':
    main()
