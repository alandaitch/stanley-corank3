"""Audita la transición de cortes al conservar primero los tríos exteriores."""
from itertools import accumulate,product
from random import Random
rng=Random(27152);n=0
for size in range(1,65):
    parts=[]
    for triples in range(size//3+1):
        for pairs in range((size-3*triples)//2+1):
            tail=[2]*pairs+[1]*(size-3*triples-2*pairs);rng.shuffle(tail)
            cuts={0,*accumulate([3]*triples+tail)}-{size}
            parts.append((triples,cuts))
    for prev,new in product(parts,repeat=2):
        if prev[0]<new[0]:continue
        assert all(t in new[1] or t-1 in new[1] for t in prev[1]);n+=1
print('transiciones comprobadas',n,'tamaño total hasta 64')
