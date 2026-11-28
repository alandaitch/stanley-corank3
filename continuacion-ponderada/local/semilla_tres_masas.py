"""Verificación racional, paredes y grados. Sólo requiere la biblioteca estándar."""
from itertools import combinations,product
from collections import Counter
from math import comb
w=[2,2,3,3,4,4];W=sum(w)
coords=[(1,1,1),(-1,1,1),(1,2,1),(-1,-2,1),(2,2,1),(2,-2,1),(1,0,0),(0,1,0),(0,0,1)]
edges=[[(0,1),(2,4),(3,5)],[(0,2),(1,3),(4,5)],[(0,4),(1,5),(2,3)]]
def dep(v,u,s):return not sum(v[j]*(u[(j+1)%3]*s[(j+2)%3]-u[(j+2)%3]*s[(j+1)%3]) for j in range(3))
L={p for p in combinations(range(9),3) if dep(*(coords[i] for i in p))}
assert L=={(i,j,6+k) for k,E in enumerate(edges) for i,j in E}
T=[(1,3,11),(1,8,6),(3,9,3),(4,1,10),(5,2,8),(5,5,5),(7,3,5),(7,6,2),(9,3,3),(10,4,1)]
I=set()
for x in T:
    assert sum(x)==W-3
    for i,j,cs in ((0,1,(4,11)),(1,2,(5,10)),(0,2,(6,12))):
        assert any(x[i]<c and x[j]<W-c for c in cs)
    I.update(product(*(range(v+1) for v in x)))
target=Counter({0:1})
for i,j in combinations(range(6),2):target[W-w[i]-w[j]]-=1
for a in w:target[W-a]+=4
real=Counter(map(sum,I))
assert all(real[d]==sum(z*comb(d-k+2,2) for k,z in target.items() if k<=d) for d in range(W-2))
print('Determinantes',comb(9,3),'triples',sorted(L))
print('h del núcleo',tuple(real[d] for d in range(W-2)),'monomios',len(I),'ápices',len(T))
