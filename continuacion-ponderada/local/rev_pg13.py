"""Revisión independiente de la pila publicada por Hall para el plano de orden tres."""
from collections import Counter
from functools import lru_cache
from itertools import accumulate,combinations,product
from math import comb

w=(7,7,12,7,10,10,7,6,11,8,12,12,6)
stack=((0,(27,26,30,25)),(1,(21,28,33,19)),(4,(18,27,29,17)),(2,(17,25,30,7)),(8,(14,22,6,26)),(5,(7,20,12,19)),(3,(20,19,12)),(6,(14,18,12)),(7,(8,6,12,12)),(9,(12,6,12)))

def project(v):
    lead=next(x for x in v if x)
    return tuple(x*lead%3 for x in v)

P=sorted({project(v) for v in product(range(3),repeat=3) if any(v)})
L=set()
for u,v in combinations(P,2):
    row={project(tuple((a*x+b*y)%3 for x,y in zip(u,v)))
         for a,b in product(range(3),repeat=2) if a or b}
    L.add(frozenset(P.index(t) for t in row))
assert len(L)==13 and all(len(G)==4 for G in L)
z=0;remain=set(range(13));I=set(); tops=[]
for c,parts in stack:
    remain.remove(c)
    groups={frozenset(G&remain) for G in L if c in G and G&remain}
    assert sorted(sum(w[i] for i in g) for g in groups)==sorted(parts)
    for u in list(accumulate(parts))[:-1]:
        tops.append((sum(parts)-u-1,u-1,z+w[c]-1))
    z+=w[c]
for x,y,z in tops:
    I.update(product(range(x+1),range(y+1),range(z+1)))
assert len(set(tops))==len(tops) and {sum(T) for T in tops}=={sum(w)-3}
h=Counter(map(sum,I))
@lru_cache(None)
def subsetnum(s):
    if not s:return (1,)
    old=subsetnum(s[1:]);a=s[0];f=[0]*(len(old)+a)
    for i,v in enumerate(old):f[i]+=v;f[i+a]-=v
    return tuple(f)
N=sum(w); num=Counter()
for mask in range(1<<len(w)):
    support={i for i in range(len(w)) if mask>>i&1}
    if any(support<=G for G in L):continue
    weights=tuple(sorted(w[i] for i in support));offset=N-sum(weights)
    for j,x in enumerate(subsetnum(weights)):num[offset+j]+=x
for j in range(N+1):
    assert h[j]-3*h[j-1]+3*h[j-2]-h[j-3]==num[j]
print('rectas',len(L),'capas',len(stack),'máximos',len(tops),'grado',N-3,'monomios',len(I))
