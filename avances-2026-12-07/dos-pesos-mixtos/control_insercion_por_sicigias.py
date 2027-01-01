"""Comprobación de inserciones y contactos. Python 3.10 o posterior."""

from collections import Counter
from functools import cache
from itertools import product
from random import Random


@cache
def level(c,d):
    if c==1:
        return ((d,),)
    return tuple((j,)+v for j in range(d+1) for v in level(c-1,d-j))


@cache
def shift(x,i,k=1):
    return x[:i]+(x[i]+k,)+x[i+1:]


def ideal(tops):
    return frozenset(x for top in tops for x in product(*(range(a+1) for a in top)))


def subsets(items):
    for mask in range(1<<len(items)):
        yield [v for i,v in enumerate(items) if mask>>i&1]


def downsets(c,d):
    if d<0:
        yield frozenset()
        return
    for low in downsets(c,d-1):
        possible=[x for x in level(c,d)
                  if all(shift(x,i,-1) in low for i in range(c) if x[i])]
        for extra in subsets(possible):
            yield low.union(extra)


def section(E,c):
    return tuple(frozenset(v[:i]+(0,)+v[i:] for v in E[i]) for i in range(c))


def truncate(U,D):
    return frozenset(shift(v,i,h) for i,F in enumerate(U) for v in F
                     for h in range(D-sum(v)+1))


def contacts(A,C,c,d):
    # Aristas por pares de direcciones. Componentes por expansión.
    reason = set()
    for x in C:
        t = sum(x)
        if t>d:
            continue
        B = {i:shift(x,i) for i in range(c) if shift(x,i) in C}
        if x not in A:
            for i in range(c):
                if x[i]==0 and all(j==i for j in B):
                    reason.add("borde")
        todo = set(B)
        parts = []
        while todo:
            seen = {todo.pop()}
            while add:={j for j in todo if any(shift(B[i],j) in C for i in seen)}:
                seen.update(add)
                todo.difference_update(add)
            parts.append(seen)
        if len(parts)>=2:
            if x not in A:
                reason.add("cruce")
            elif t<d and any(not any(B[i] in A for i in Q) for Q in parts):
                reason.add("interior")
    return reason


def numerator(A):
    H = Counter(map(sum,A))
    N = Counter()
    for d,c in H.items():
        for k,z in enumerate((1,-3,3,-1)):
            N[d+k] += z*c
    return N


def check(A,U,c,d,stats,expected=None):
    C = truncate(U,d+2)
    if not A<=C or sum(sum(x)==d+1 for x in C)!=sum(map(len,U)):
        assert expected is None
        return
    HC = Counter(map(sum,C))
    R = Counter({j:HC[j]-HC[j-1] for j in range(d+2)})
    bad = contacts(A,C,c,d)
    if expected is not None:
        assert bad == expected
    stats[tuple(sorted(bad))]+=1
    overlaps = Counter(v for i,E in enumerate(U) for y in E
                        for v in (shift(y,i,t) for t in range(d+2-sum(y))))
    assert ("cruce" in bad)==any(r>=2 and x not in A for x,r in overlaps.items())
    for f in (1,d+3):
        ext = set(A)
        for i,F in enumerate(U):
            for y in F:
                k=0
                while shift(y,i,k) in A:
                    k+=1
                ext.update(shift(y,i,j) for j in range(k,k+f))
        H = Counter(sum(x)+f for x in A)
        for q,r in R.items():
            for j in range(f):
                H[q+j]+=r
        series = H==Counter(map(sum,ext))
        assert series==("cruce" not in bad)
        prev = {shift(x,i,-1) for x in ext for i in range(c) if x[i]}
        assert prev<=ext
        tops = ext-prev
        pure = all(sum(x)==d+f for x in tops)
        assert (pure and series)==(not bad)
        if not bad:
            positions = {shift(x,i,f) for x in A if sum(x)==d
                         for i in range(c) if shift(x,i,-x[i]) in U[i]}
            positions.update(shift(y,i,f-1) for i,F in enumerate(U)
                             for y in F if sum(y)==d+1)
            assert positions==tops
            if c==3 and expected is not None:
                lhs = numerator(ext)
                rhs = Counter()
                for j,k in numerator(A).items():
                    rhs[j+f]+=k
                for j,k in R.items():
                    for p,v in enumerate((1,-2,1)):
                        rhs[j+p]+=v*k
                        rhs[j+p+f]-=v*k
                assert lhs==rhs


def explore(c,d,sample=0):
    A = [ideal(T) for T in subsets(level(c,d)) if T]
    F = list(downsets(c-1,d+1))
    stats = Counter()
    if sample:
        R = Random(c*64+d)
        sections = []
        for i in range(c):
            def upper(Y):
                return {p[:i]+(d+1-sum(p),)+p[i:] for p in Y}
            sections.append([(Y,upper(Y)) for Y in F])
        def compatible():
            for _ in range(sample):
                U,seen = [None]*c,set()
                for i in R.sample(range(c),c):
                    opts = [(Y,V) for Y,V in sections[i] if not seen.intersection(V)]
                    U[i],V = R.choice(opts)
                    seen.update(V)
                low = truncate(section(U,c),d)
                eligible = [a for a in A if a<=low]
                if eligible:
                    yield R.choice(eligible),U
        data = compatible()
    else:
        data = ((a,U) for a in A for U in product(F,repeat=c))
    for a,U in data:
        check(a,section(U,c),c,d,stats)
    print("variables",c,"grado",d,"muestra",sample,"casos",sum(stats.values()),sorted(stats.items()))


def boxes(S):
    return ideal(tuple(x-1 for x in v) for v in S)


def examples():
    stats = Counter()
    for a,b,z in product(range(1,5),repeat=3):
        A = boxes([(2*a,b,z),(a,a+b,z),(a,b,a+z)])
        U = section((boxes([(b,z)]),boxes([(a,a+z)]),boxes([(a,b)])),3)
        n = 2*a+b+z
        check(A,U,3,n-3,stats,set())
        target = Counter({0:1,n:-3})
        for x in (2*a,b+z,a+b,a+b,a+z,a+z):
            target[n-x]-=1
        for x in (a,a,b,z):
            target[n-x]+=2
        assert numerator(A)==target
    A = boxes([(1,1,3),(1,2,2),(3,1,1)])
    U = section((boxes([(1,2)]),boxes([(1,3)]),boxes([(1,1)])),3)
    check(A,U,3,2,stats,{"interior"})
    A = ideal([v for v in level(3,3) if v!=(3,0,0)])
    E = ideal(level(2,3)+((0,4),(1,3),(2,2)))
    check(A,section(((),(),E),3),3,3,stats,{"borde"})
    print("Ejemplos",sorted(stats.items()))


if __name__=="__main__":
    for d in range(6):
        explore(2,d)
    explore(3,0)
    explore(3,1)
    explore(4,0)
    explore(3,2,4096)
    explore(4,1,4096)
    explore(5,0,4096)
    examples()
