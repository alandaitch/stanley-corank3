"""Pegado de bloques y restricciones por filtros principales."""
from collections import Counter
from itertools import combinations, product
from math import comb

A = [
    ((0,0,0), (11,7,8)),
    ((11,0,0), (14,3,9)), ((11,3,0), (13,7,6)),
    ((0,7,0), (12,11,3)), ((0,7,3), (8,10,8)),
    ((0,0,8), (5,9,12)), ((5,0,8), (11,5,10))]
B = [A[0], ((0,0,8), (6,7,13)), ((6,0,8), (11,3,12)),
     A[1], A[2], A[3], ((0,7,3), (5,9,12))]

W = [9,5,4,3,3,2]
cuts = [0,9,14,18,21,24,26]
triangles = [{1,3,5},{0,3,4},{2,4,5}]


def geometric_h(m):
    """Numerador por incidencias sobre todas las rectas de la unión."""
    weights = W*m
    n = sum(weights)
    long = [{j+6*i for j in t} for i in range(m) for t in triangles]
    lines = long + [pair for pair in combinations(range(6*m),2)
                    if not any(set(pair)<=t for t in long)]
    F = Counter({0:1})
    for L in lines:
        F[n-sum(weights[i] for i in L)] -= 1
    for i,w in enumerate(weights):
        F[n-w] += sum(i in L for L in lines)-1
    return [sum(v*comb(j-i+2,2) for i,v in F.items() if i<=j) for j in range(n-2)]


def add(v,w):
    return tuple(i+j for i,j in zip(v,w))


def window(m,i):
    return (26*(m-i-1),26*i,0)


def assemble(bits):
    m = len(bits)
    cross = []
    for i,j in combinations(range(m),2):
        x = window(m,j)[0]
        y = window(m,i)[1]
        for v,w in product(range(6),repeat=2):
            X = x+cuts[v+1]
            Y = y+cuts[w+1]
            height = 26*m-X-Y
            assert height>=0
            if height:
                cross.append(((x+cuts[v],y+cuts[w],0),(X,Y,height)))
    # Cada caja mixta tiene el mismo origen horizontal que su rectángulo.
    out = sorted(cross,key=lambda z:sum(z[0]))
    for i,bad in enumerate(bits):
        offset = window(m,i)
        out.extend((add(b,offset),add(p,offset)) for b,p in (A if bad else B))
    return out


def private(sites):
    """Criterio necesario para la última caja, con origen máximo."""
    for i,p in enumerate(sites):
        rest = sites[:i]+sites[i+1:]
        b = tuple(max([0]+[q[j] for q in rest if all(
            q[k]>=p[k] for k in range(3) if k!=j)]) for j in range(3))
        if not any(all(x<y for x,y in zip(b,q)) for q in rest):
            yield p


def restriction(cajas,v):
    return [(tuple(max(0,i-j) for i,j in zip(b,v)),tuple(i-j for i,j in zip(p,v)))
            for b,p in cajas if all(i>j for i,j in zip(p,v))]


def cells(caja):
    b,p=caja
    return product(*(range(i,j) for i,j in zip(b,p)))


def check(bits,series):
    boxes = assemble(bits)
    m = len(bits)
    assert len(boxes)==len(set(boxes))==series[-1]==18*m*m-12*m+1
    mask = set()
    for b,p in boxes:
        assert sum(p)==26*m
        for v in cells((b,p)):
            assert v not in mask
            mask.add(v)
            if not any(bits):
                for j in range(3):
                    if v[j]:
                        assert v[:j]+(v[j]-1,)+v[j+1:] in mask
    for v in mask:
        for j in range(3):
            if v[j]:
                assert v[:j]+(v[j]-1,)+v[j+1:] in mask
    vals = Counter(map(sum,mask))
    assert [vals[j] for j in range(len(series))]==series
    for i,bad in enumerate(bits):
        child = restriction(boxes,window(m,i))
        assert child==(A if bad else B)
        if bad:
            P = [p for b,p in child]
            assert set(private(P))<={P[0]} and not list(private(P[1:]))
    return set(boxes),{p for b,p in boxes}


for m in range(1,5):
    h = geometric_h(m)
    targets = {}
    for bits in product((0,1),repeat=m):
        boxes,sites = check(bits,h)
        for other,(Q,R) in targets.items():
            d = sum(x!=y for x,y in zip(bits,other))
            assert len(boxes-Q)==3*d and len(sites-R)==2*d
        targets[bits]=(boxes,sites)
    print('Bloques',m,'ideales',len(targets),'sitios',h[-1],'monomios por ideal',sum(h))
