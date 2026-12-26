"""Añadido de la segunda vuelta. Extensiones de geometrías y actividad externa."""

from itertools import combinations
from control_poligonos import triples, ray_solution


def geometry(r):
    if r == 2:
        yield (frozenset({0,1}),)
        return
    last = r-1
    for lines in geometry(r-1):
        def extend(j,chosen,free):
            yield (tuple(L|{last} if i in chosen else L for i,L in enumerate(lines))
                   + tuple(frozenset({u,last}) for u in sorted(free)))
            for i in range(j,len(lines)):
                if lines[i] <= free:
                    yield from extend(i+1,chosen|{i},free-lines[i])
        yield from extend(0,set(),set(range(last)))


def weights(r,n):
    for cuts in combinations(range(1,n),r-1):
        boundaries = (0,) + cuts + (n,)
        A = tuple(b-a for a,b in zip(boundaries,boundaries[1:]))
        if tuple(sorted(A))==A:
            yield A


def activity(A,lines):
    X = sum(([i]*t for i,t in enumerate(A)),[])
    line = {(i,j):L for L in lines for i,j in combinations(sorted(L),2)}
    H = [0]*(len(X)-2)
    for a,b,c in combinations(range(len(X)),3):
        i,j,k = X[a],X[b],X[c]
        if i==j or j==k or k in line[i,j]:
            continue
        d = (a + sum(t!=i for t in X[a+1:b])
             + sum(t not in line[i,j] for t in X[b+1:c]))
        H[d] += 1
    return tuple(H)


def possible(n):
    sites = list(triples(n,1))
    shadow = [[u for u in triples(d)] for d in range(n-2)]
    bits = [[sum(1<<i for i,v in enumerate(sites) if all(a>b for a,b in zip(v,u)))
             for u in layer] for layer in shadow]
    output = set()
    for mask in range(1<<len(sites)):
        H = tuple(sum(bool(mask&p) for p in layer) for layer in bits)
        if H not in output and ray_solution({v for i,v in enumerate(sites) if mask>>i&1}):
            output.add(H)
    return output


for n in range(3,8):
    counts, found = 0,set()
    for r in range(3,n+1):
        for A in weights(r,n):
            for lines in geometry(r):
                if len(lines)>1:
                    counts += 1
                    found.add(activity(A,lines))
    fits = possible(n)
    assert found <= fits
    print(n, counts, len(found), len(fits))
