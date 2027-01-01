"""Comprobar inserciones de polígonos usando baricentros de celdas unitarias."""

from collections import Counter
from functools import lru_cache
from itertools import product
from random import Random

axes = tuple(range(3))
rng = Random(331018)
kinds = Counter()


def lattice(n):
    return tuple((i,j,n-i-j) for i in range(n+1) for j in range(n+1-i))


@lru_cache(None)
def grid(n):
    return tuple(tuple(3*x+h for x in v) for h in (1,2) for v in lattice(n-h))


def contains(P, v):
    return all(P[0][i] <= v[i] <= P[1][i] for i in axes)


@lru_cache(None)
def cells(n,P):
    return tuple(u for u in grid(n)
                 if all(3*P[0][i] < u[i] < 3*P[1][i] for i in axes))


@lru_cache(None)
def corners(n, P):
    return tuple(v for v in lattice(n) if contains(P,v)
                 and sum(v[i] in (P[0][i],P[1][i]) for i in axes) >= 2)


def vertices(n,config):
    V = {u for u in lattice(n) if min(u)==0}
    for P in config:
        V.update(corners(n,P))
    return tuple(sorted(V))


def validate(n,config):
    V = vertices(n,config)
    hist = Counter()
    seen = set()
    for P in config:
        lo, hi = P
        M = n-sum(lo)
        d = [lo[i]+M-hi[i] for i in axes]
        assert min(lo)>=0 and M>0 and 0<=min(d)<=max(d)<M
        assert sum(d)-min(d)<=M
        hist[M]+=1
        hist.subtract(t for t in d if t)
        for v in V:
            if contains(P, v) and any(v[i]==hi[i] for i in axes):
                assert v in corners(n,P), (P,v)
        for cell in cells(n,P):
            assert cell not in seen, (config, P, cell)
            seen.add(cell)
    assert len(seen)==n*n
    return hist


class Source:
    def __init__(self,n,config):
        self.n, self.parts = n, tuple(sorted(config))
        self.v = vertices(n, config)
        self.hist = validate(n,config)
        self.steps = {}
        self.sides = {}
        for i in axes:
            for P in config:
                self.sides[i,P] = tuple(v for v in self.v if v[i]==P[0][i] and contains(P,v))
        for i in axes:
            for v in self.v:
                allowed = set()
                for P in config:
                    if not contains(P,v):
                        continue
                    if v[i]-P[0][i] == n-sum(P[0]):
                        for w in self.sides[i,P]:
                            allowed.add((v,w,P))
                    for k in axes:
                        if k!=i and v[k]==P[0][k]:
                            for w in self.sides[k,P]:
                                if w[i]<v[i]:
                                    allowed.add((v,w,()))
                self.steps[i,v] = sorted(allowed)
        self.centers = [(u,()) for u in self.v] + [(P[0],P) for P in self.parts]

    def paths(self,i,b,P,many):
        starts = self.sides[i,P] if P else (b,)
        def descend(v):
            if v[i]==0:
                yield ()
                return
            steps = self.steps[i,v]
            if many and steps:
                steps = (rng.choice(steps),)
            for step in steps:
                for rest in descend(step[1]):
                    yield (step,)+rest
        if not b[i]:
            return [()]
        return [p for v in ((rng.choice(starts),) if many else starts) for p in descend(v)]

    def choices(self,many):
        centers = self.centers if not many else (rng.choice(self.centers),)
        for b,P in centers:
            for paths in product(*(self.paths(i,b,P,many) for i in axes)):
                yield b,P,paths

    def label(self,u,b,P,paths):
        # Punto interior de una celda, en coordenadas multiplicadas por tres.
        low = [i for i in axes if u[i]<3*b[i]]
        if len(low)==2:
            return 3-sum(low)
        if not low:
            assert P
            above = [i for i in axes if u[i]>3*P[1][i]]
            assert len(above)==1
            return above[0]
        i, = low
        j,k = [d for d in axes if d != i]
        v,w,_ = next(step for step in paths[i] if 3*step[1][i]<u[i]<3*step[0][i])
        det = (u[j]-3*v[j])*(v[i]-w[i]) - (w[j]-v[j])*(3*v[i]-u[i])
        assert det
        return j if det>0 else k

    def grow(self,a,b,P,paths):
        new, amounts, skip = [], [], set()
        def plus(X,i):
            return tuple(v+a*(j==i) for j,v in enumerate(X))

        kinds["pieza central" if P else "vértice"]+=1
        new.append((b, tuple(x+a for x in (P[1] if P else b))))
        if P:
            skip.add(P)
            amounts.append(self.n-sum(b))
            if any(P[1][i]==b[i]+self.n-sum(b) for i in axes):
                kinds["centro con d=0"]+=1
        for i,path in enumerate(paths):
            for v,w,Q in path:
                amounts.append(v[i]-w[i])
                if not Q:
                    kinds["lado"]+=1
                    k, = [d for d in axes if w[d]==v[d]]
                    if not v[k]:
                        kinds["lado de borde"]+=1
                    if any(u[k]==v[k] and w[i]<u[i]<v[i] for u in self.v):
                        kinds["lado subdividido"]+=1
                    base = tuple(min(v[d],w[d]) for d in axes)
                    top = tuple(max(v[d],w[d])+a*(i!=d) for d in axes)
                    new.append((base,top))
                else:
                    kinds["interior"]+=1
                    if any(v[j]==w[j] for j in axes):
                        kinds["pieza por lado propio"]+=1
                    assert Q not in skip
                    skip.add(Q)
                    new.append((Q[0], tuple(x+a*(d!=i) for d,x in enumerate(Q[1]))))
        assert sum(amounts)==self.n
        for Q in self.parts:
            if Q not in skip:
                i, = {self.label(u,b,P,paths) for u in cells(self.n,Q)}
                new.append(tuple(plus(X,i) for X in Q))
        expected = self.hist.copy()
        expected[a]+=1-len(amounts)
        expected.subtract(amounts)
        expected.update(t+a for t in amounts)
        assert expected == validate(self.n+a, new)
        return self.n+a, tuple(sorted(new))


def tri(n):
    return n, (((0,0,0),(n,n,n)),)


def mesh(n):
    return n, tuple((u,tuple(x+1 for x in u)) for d in (1,2) for u in lattice(n-d))


def run():
    checked, outputs = 0, set()
    for n, config in [tri(2), tri(3), tri(4), mesh(2), mesh(3), mesh(4)]:
        initial = Source(n, config)
        for choice in initial.choices(False):
            for a in (1,3):
                outputs.add(initial.grow(a,*choice))
                checked += 1
    print("recorridos iniciales", checked, "resultados distintos",len(outputs), flush=True)
    pool = sorted(outputs)
    for trial in range(180):
        n,config = rng.choice(pool)
        for step in range(4):
            a = rng.choice((1,2,3))
            initial = Source(n,config)
            options = list(initial.choices(True))
            assert len(options)==1
            n,config = initial.grow(a,*options[0])
            checked += 1
    print("total comprobado",checked)
    for key in sorted(kinds):
        print(key,kinds[key])


if __name__=="__main__":
    run()


def fano(w,a):
    lines = [{int(c) for c in word} for word in "012 034 135 245 056 146 236".split()]
    weights = [w,2*w,w,2*w,2*w,w,a]
    n, parts = tri(4*w)
    for i,(center,t,curves) in enumerate((
        ((0,0,4),0,((),(),((0,0,4),(0,1,3),(0,2,2),(0,4,0)))),
        ((0,0,4),2,((),(),((2,0,4),(3,0,3),(6,0,0)))),
        ((0,0,4),4,((),(),((2,2,4),(2,3,3),(2,6,0)))),
        ((3,2,4),0,(((3,2,4),(0,5,4)),((3,2,4),(5,0,4)),((3,2,4),(3,6,0))))
    ),start=3):
        initial = Source(n,parts)
        b = tuple(w*c for c in center)
        P = next(P for P in parts if P[0]==b and n-sum(b)==w*t) if t else ()
        assert (b,P) in initial.centers
        rays = [w*t] if t else []
        paths = []
        for j,curve in enumerate(curves):
            path = []
            pts = [tuple(w*c for c in v) for v in curve]
            if pts:
                assert pts[0] in (initial.sides[j,P] if P else (b,))
                assert pts[-1][j]==0
            else:
                assert b[j]==0
            for v,u in zip(pts,pts[1:]):
                step, = [s for s in initial.steps[j,v]
                         if s[1]==u and bool(s[2])==(i==6 and j==2)]
                path.append(step)
                rays.append(v[j]-u[j])
            paths.append(path)
        assert sorted(rays)==sorted(sum(weights[j] for j in L if j<i)
                                    for L in lines if i in L and min(L)<i)
        n,parts = initial.grow(weights[i], b,P,paths)
    sites = [v for v in vertices(n,parts) if min(v)>0]
    assert len(parts)==12 and len(sites)==8
    # Comparación independiente por soportes no colineales.
    num = Counter()
    for mask in range(128):
        support = {i for i in range(7) if mask & (1<<i)}
        if any(support <= line for line in lines):
            continue
        subset = mask
        while True:
            d = n-sum(weights[i] for i in range(7) if subset & (1<<i))
            num[d] += (-1)**((mask^subset).bit_count())
            if not subset:
                break
            subset = (subset-1) & mask
    H = [num[i] for i in range(n+1)]
    for _ in range(3):
        for j in range(1,n+1):
            H[j]+=H[j-1]
    assert H[-3:]==[0,0,0]
    counts = [sum(any(all(v[i]>u[i] for i in axes) for v in sites)
                  for u in lattice(d)) for d in range(n-2)]
    assert counts == H[:-3]
    print("Fano",w,a,counts)


if __name__=="__main__":
    for w,a in ((1,1),(1,3),(2,5),(3,2)):
        fano(w,a)
