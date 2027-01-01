"""Cálculo propio de la tabla y de las dos igualdades del ejemplo."""
from itertools import combinations, product
from collections import Counter
from revision import series

original = "012 034 056 135 146 236 245".split()
reemplazo = "012 034 156 035 146 236 245".split()
P = [tuple(map(int,s)) for s in
     "0100021 0100221 0100222 0102222 0110121 0110221 0112221 0112222".split()]


def bases(sin):
    return {frozenset(map(int,x)) for x in combinations('0123456',3) if ''.join(x) not in sin}


A,B = bases(original),bases(reemplazo)
assert len(A)==len(B)==28
for X in (A,B):
    assert all(any(b<=set(t) for b in X) for t in combinations(range(7),4))
assert all(any(set(t)<=b for b in B) for t in combinations(range(7),2))

tuplas = {v for p in P for v in product(*[[i for i,j in enumerate(p) if j==c] for c in range(3)])}
assert {frozenset(x) for x in tuplas}==B and len(tuplas)==28
for k in range(3,7):
    print("Parejas",k,sorted(str(i)+str(j) for i,j,h in tuplas if h==k))

cajas = [tuple(p.count(i) for i in range(3)) for p in P]
X = set.union(*[set(product(*map(range,b))) for b in cajas])
alturas = [sum(1 for _,_,k in X if k==j) for j in range(4)]
print("Anchuras",cajas)
print("Áreas",alturas)
assert alturas==[12,8,5,3] and len(X)==len(B)
d = Counter()
for w in product(range(1,4),repeat=7):
    assert series(B,P,w)
    assert series(A,P,w)==(w[0]==w[1] or w[3]==w[6])
    d[(w[0]==w[1],w[3]==w[6])] += 1
print("Pesos",sorted(d.items()))
