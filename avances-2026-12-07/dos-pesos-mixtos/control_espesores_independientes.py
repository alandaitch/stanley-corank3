"""Control finito de caminos para tres sitios. No se usa en la prueba."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, permutations
from math import gcd
from random import Random

rng = Random(1712)
stats = Counter()


def rank(rows):
    pivots = {}
    for row in rows:
        row = list(row)
        for j in range(len(row)):
            if not row[j]:
                continue
            if j not in pivots:
                pivots[j] = row
                break
            p = pivots[j]
            row = [x*p[j] - row[j]*y for x,y in zip(row,p)]
    return len(pivots)


def profile(P,n):
    # Invertir primero el numerador de las tres cajas.
    f = Counter()
    for l in (1,2,3):
        for sub in combinations(P,l):
            a,b,c = map(min,zip(*sub))
            z = (-1)**(l+1)
            for t in (a,b,c,a+b+c):
                f[n-t] += z
            for t in (a+b,a+c,b+c):
                f[n-t] -= z
    assert f.pop(0)==3
    return tuple(sorted((k,v) for k,v in f.items() if v))


def models(n):
    for m in (4,5):
        L = [tuple(R) for R in combinations(range(m),2)]
        if m==5:
            L = [tuple(range(4))]+[(x,4) for x in range(4)]
        f = [sum(x in R for R in L) for x in range(m)]
        for w in combinations_with_replacement(range(1,n),m-1):
            if sum(w)>=n or (m==4 and n-sum(w)<w[-1]):
                continue
            a = (*w,n-sum(w))
            F = Counter(sum(a[x] for x in R) for R in L)
            for x in range(m):
                F[a[x]] -= f[x]-1
            yield tuple(sorted((k,v) for k,v in F.items() if v)), (a,L,f)


def analyze(P,a,L,f):
    n,m = sum(a),len(a)
    K = max(map(len,L))
    h = sorted({z for x,y,z in P},reverse=True)
    B = n-h[0]
    b = [z-y for z,y in zip(h,h[1:]+[0])]
    d = len(h)
    stats['ejes'] += 1
    stats['alturas '+str(d)] += 1
    outside = {i for i,x in enumerate(a) if x%gcd(*b)}
    if n%gcd(*b):
        assert any(outside.issubset(R) for R in L)
        stats['total fuera'] += 1
    corner = defaultdict(list)
    gaps,ages,arrows = [],[],[]
    for j,z in enumerate(h):
        M = n-z
        all_xy = [(x,y) for x,y,t in P if t>=z]
        pts = sorted((x,y) for x,y in all_xy if not any(
            u>=x and v>=y and (u,v)!=(x,y) for u,v in all_xy))
        g = [M-p[0]-q[1] for p,q in zip([(0,M)]+pts,pts+[(M,0)])]
        ages.append([M-x-y for x,y in pts if M>x+y])
        for p in pts:
            corner[p].append(j)
        assert min(g)>0 and sum(g)==M+sum(ages[-1])
        gaps.append(sorted(g))
        arrows.extend((u+b[j],u,j) for u in g)
    assert len(corner)==3
    if any(ages):
        stats['con herencia'] += 1
    starts = [(sum(a[x] for x in R),R,()) for R in L]
    for span in corner.values():
        assert len(span)==max(span)-min(span)+1
        starts.append((sum(b[j] for j in span),(),span))
    ends = [(B,-1)]+[(v,x) for x,v in enumerate(a) for _ in range(f[x]-1)]
    for _ in range(3):
        rng.shuffle(starts)
        rng.shuffle(ends)
        rng.shuffle(arrows)
        exits = defaultdict(list)
        for v,x in ends:
            exits[v].append((None,x))
        for v,u,j in arrows:
            exits[v].append((u,j))
        for choices in exits.values():
            rng.shuffle(choices)
        D,E = [],[]
        for v,R,span in starts:
            coeff = [-int(j in span) for j in range(d)]
            while True:
                u,i = exits[v].pop()
                if u is None:
                    break
                coeff[i] += 1
                v = u
            D.append([int(x in R)-int(x==i or i<0) for x in range(m)])
            E.append([c-int(i<0) for c in coeff])
            assert sum(x*y for x,y in zip(a,D[-1]))==sum(x*y for x,y in zip(b,E[-1]))
        assert not any(exits.values())
        t = rank(D)
        c = rank([u+v for u,v in zip(D,E)])
        stats['caminos, familias'] += 1
        assert t>=m-K and (d<=m-K or c>m-K)
        if d==m-K+1 and c==d and rank(E)==d:
            stats['una altura mas y rango completo'] += 1
        if t==m-K:
            J = {x for x in range(m) if all(row[x]==0 for row in D)}
            assert tuple(sorted(J)) in L and len(J)==K
            if t==c:
                stats['recuperados'] += 1
                assert B==sum(a[x] for x in J)
                assert d==m-K
                assert any(bridge(order,a,b,L,J,gaps,ages)
                           for order in permutations(sorted(set(range(m))-J)))
            else:
                stats['relacion efectiva'] += 1


def bridge(order,a,b,L,J,gaps,ages):
    prior = set(J)
    for j,x in enumerate(order):
        if a[x]!=b[j]:
            return False
        rays = [sum(a[p] for p in R if p in prior)
                for R in L if x in R and prior.intersection(R)]
        if sorted(rays+ages[j])!=gaps[j]:
            return False
        prior.add(x)
    return True


if __name__=='__main__':
    assert __debug__
    for n in range(4,11):
        ref = defaultdict(list)
        for f,T in models(n):
            ref[f].append(T)
        points = [(x,y,n-x-y) for x in range(1,n) for y in range(1,n-x)]
        for P in combinations(points,3):
            stats['ternas de sitios'] += 1
            for T in ref[profile(P,n)]:
                stats['soluciones'] += 1
                analyze(P,*T)
    for k,v in sorted(stats.items()):
        print(k,v)
