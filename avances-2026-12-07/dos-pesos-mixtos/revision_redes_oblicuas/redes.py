"""Recuperar caras por recorridos orientados. Probar redes mínimas y triangulaciones."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import atan2
from random import Random

rng = Random(201403)
axes = range(3)


@lru_cache(None)
def simplex(n):
    return tuple((i,j,n-i-j) for i in range(n+1) for j in range(n-i+1))


def inside(n):
    return [p for p in simplex(n) if min(p)>0]


def det(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def side(a,b):
    return (a,b) if a<b else (b,a)


def sides(poly):
    return [side(poly[i-1],poly[i]) for i in range(len(poly))]


@lru_cache(None)
def conflict(left,right):
    a,b = left
    c,d = right
    if a==c or a==d or b==c or b==d:
        common, = set(left) & set(right)
        u, = set(left)-{common}
        v, = set(right)-{common}
        return det(common,u,v)==0 and not (min(u,v)<common<max(u,v))
    if not det(a,b,c) and not det(a,b,d):
        return not (b<c or d<a)
    return det(a,b,c)*det(a,b,d)<=0 and det(c,d,a)*det(c,d,b)<=0


def minimal(S,n):
    edges = set()
    for p in S:
        for i in axes:
            j,k = (i+1)%3,(i+2)%3
            r = list(p)
            r[j]+=r[i]
            r[i]=0
            q = tuple(r)
            for v in S:
                if v!=p and v[i]>q[i] and v[j]>=p[j] and v[k]>=p[k]:
                    q=v
            edges.add(side(p,q))
    for a,b in combinations(edges,2):
        assert not conflict(a,b), (S,a,b)
    return sorted(edges)


def orient(p,q):
    return atan2(q[1]-p[1],q[0]-p[0])


def faces(n,E):
    V = {p for a in E for p in a}
    boundary = sorted((p for p in simplex(n) if not min(p)),
                      key=lambda p: atan2(3*p[1]-n,3*p[0]-n))
    V.update(boundary)
    all_edges = sides(boundary) + list(E)
    adj = {v:[] for v in V}
    for a,b in all_edges:
        adj[a].append(b)
        adj[b].append(a)
    turn = {}
    for v,links in adj.items():
        links.sort(key=lambda p: orient(v,p))
        for i,p in enumerate(links):
            turn[p,v] = (v,links[i-1])
    result,outer = [],0
    exterior = set(boundary)
    while turn:
        initial = step = next(iter(turn))
        poly = []
        while step in turn:
            poly.append(step[0])
            step = turn.pop(step)
        assert step==initial and len(poly)==len(set(poly))
        turns = [det(poly[i-2],poly[i-1],poly[i]) for i in range(len(poly))]
        if max(turns)<=0:
            assert set(poly)==exterior and min(turns)<0
            outer+=1
        else:
            assert min(turns)>=0, (poly,turns)
            result.append(poly)
    assert outer==1 and len(result)==1+len(E)-(len(V)-len(boundary))
    assert sum(sum(det(f[0],f[i-1],f[i]) for i in range(2,len(f))) for f in result)==n*n
    return result


def mass(f,n):
    return n-sum(map(min,zip(*f)))


@lru_cache(None)
def box(v):
    return frozenset(product(*(range(x) for x in v)))


def test_series(n,S,E,F):
    poly = Counter({0:len(S),n:-1})
    poly.update(mass(f,n) for f in F)
    poly.subtract(mass(e,n) for e in E)
    T = set()
    for v in S:
        T.update(box(v))
    direct = Counter()
    for t in T:
        for i,k in enumerate((1,-3,3,-1)):
            direct[n-3-sum(t)+i]+=k
    assert direct==poly, (n,S,E,F,poly,direct)
    if n!=7:
        diff=Counter({(0,0,0):-1})
        diff.update(tuple(map(min,zip(*f))) for f in F)
        diff.subtract(tuple(map(min,zip(*e))) for e in E)
        diff.update(S)
        for x in T:
            for u in product((0,1),repeat=3):
                diff[tuple(a+b for a,b in zip(x,u))]+=(-1)**sum(u)
        assert all(v==0 for v in diff.values())


def sweep(n,exhaustive):
    pts = inside(n)
    counts = Counter()
    if exhaustive:
        samples = (S for k in range(len(pts)+1) for S in combinations(pts,k))
    else:
        samples = (rng.sample(pts,rng.randrange(len(pts)+1)) for _ in range(100))
    for S in samples:
        E = minimal(S,n)
        F = faces(n,E)
        test_series(n,S,E,F)
        counts["conjuntos"]+=1
        counts["caras"]+=len(F)
        counts["oblicuas"]+=sum(all(x!=y for x,y in zip(u,v)) for u,v in E)
    print(n,sorted(counts.items()),flush=True)


def triangulation(S,n):
    tris = [((0,0,n),(n,0,0),(0,n,0))]
    others = [p for p in simplex(n) if not min(p) and n not in p]
    extra = rng.sample(others,rng.randint(0,len(others)))
    seq = list(S)+extra
    rng.shuffle(seq)
    for p in seq:
        updated = []
        for t in tris:
            turns = [det(t[i-1],t[i],p) for i in axes]
            if min(turns)<0:
                updated.append(t)
            else:
                for i,w in enumerate(turns):
                    if w:
                        updated.append((t[i-1],t[i],p))
        tris=updated
    return sorted({e for t in tris for e in sides(t) if all(max(q)>0 for q in zip(*e))})


def descends(S,E):
    for v in S:
        for i in axes:
            if not any(v in e and all(min(e[0][j],e[1][j])==v[j] for j in axes if j!=i)
                       for e in E):
                return False
    return True


def components(S,E,n):
    V = set(S)|{v for e in E for v in e}
    total = 0
    for i,j in combinations(axes,2):
        for a in range(1,n):
            for b in range(1,n+1-a):
                rest = {v for v in V if v[i]>=a and v[j]>=b}
                while rest:
                    start = rest.pop()
                    comp = {start}
                    while True:
                        new = {v for e in E if not comp.isdisjoint(e)
                               for v in e if v in rest}
                        if not new:
                            break
                        rest -= new
                        comp |= new
                    total += int(all(min(v)>0 for v in comp))
    return total


def arbitrary(n):
    pts = inside(n)
    counts = Counter()
    for _ in range(120):
        S = rng.sample(pts,rng.randrange(len(pts)+1))
        E = triangulation(S,n)
        F = faces(n,E)
        comp = components(S,E,n)
        gap = sum(mass(f,n)**2 for f in F)-sum(mass(e,n)**2 for e in E)-n*n
        assert gap==2*comp
        assert sum(mass(f,n) for f in F)-sum(mass(e,n) for e in E)==n
        assert (gap==0)==descends(S,E)
        if not gap:
            test_series(n,S,E,F)
        counts["igualdad" if gap==0 else "exceso"]+=1
        counts["componentes"]+=comp
    print("triangulaciones",n,sorted(counts.items()),flush=True)


if __name__=="__main__":
    for n in range(3,8):
        sweep(n,True)
    for n in (8,11):
        sweep(n,False)
    # Ángulos llanos. Sitio interno de una cuerda de nivel.
    S=[(2,1,2)]
    E=[(S[0],v) for v in ((2,0,3),(2,3,0),(0,1,4))]
    F=faces(5,E)
    assert descends(S,E)
    assert not any(v[0]>2 for e in E for v in e)
    test_series(5,S,E,F)
    print("ángulo llano verificado")
    for n in (4,7,10,12):
        arbitrary(n)
