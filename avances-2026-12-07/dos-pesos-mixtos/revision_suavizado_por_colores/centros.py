"""Centros uniformes simples de rango 3, pesos propios y orden prescrito."""
from itertools import permutations, product, combinations, accumulate
from collections import Counter

RAYS=[{(0,1),(2,3)},{(0,2),(1,3)},{(0,3),(1,2)}]
UL=3
N=4
states=[tuple(accumulate((0,)+x)) for x in product((0,1),repeat=3)]

def find(D):
    def search(t,i):
        if i==len(D):
            return [] if t==(0,1,2,3) else None
        for u in states:
            a=tuple(x-y for x,y in zip(u,t))
            if all(z in (0,1) for z in a) and sum(a)==D[i]:
                suffix=search(u,i+1)
                if suffix!=None:return [a]+suffix
    V=search(states[0],0)
    assert V
    return V

def lift(a,w,ordr,V):
    cells=set()
    p=[a[i] for i in ordr]
    for row in range(4):
        h=[b+w*r[row] for b,r in zip(p+[0]*3,V)]
        m=sum(h)
        for cut in list(accumulate(h)):
            cells.update(product(range(cut),range(m-cut),range((3-row)*w,(4-row)*w)))
    cells.update(product(range(p[0]),range(p[2]),range(4*w,4*w+p[1])))
    for pt in cells:
        for i,q in enumerate(pt):
            if q:assert pt[:i]+(q-1,)+pt[i+1:] in cells
        if sum(pt)<sum(a)+4*w-3:
            assert any(pt[:i]+(q+1,)+pt[i+1:] in cells for i,q in enumerate(pt))
    return Counter(map(sum,cells))

def generating(a,w,rays):
    forbidden={frozenset((i,3+x,3+y)) for i in range(3) for x,y in rays[i]}
    out=Counter()
    masses=a+(w,)*4
    for r in range(3,8):
        for J in combinations(range(7),r):
            if frozenset(J) in forbidden:continue
            offset=sum(masses)-sum(masses[i] for i in J)
            for s in product(*(range(masses[i]) for i in J)):
                d=offset+sum(s)
                for t in product(range(2),repeat=r-3):
                    out[d+sum(t)]+=(-1)**sum(t)
    return +out

total=0
for a in [(2,3,1),(2,4,3)]:
    for w in [1,2,4]:
        for counts in product(range(3),repeat=3):
            rays=[sorted(R)[:c] for R,c in zip(RAYS,counts)]
            series=generating(a,w,rays)
            for ordr in permutations(range(3)):
                m=6-sum(counts)
                D=[counts[i] for i in ordr]+[min(2,max(0,m-2*i)) for i in range(3)]
                V=find(D)
                assert lift(a,w,ordr,V)==series
                total+=1
print('rangos tres, centros U3,3, todos los órdenes',total)
