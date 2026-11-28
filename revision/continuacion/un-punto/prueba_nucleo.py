"""Autocontrol: vector h por fórmula de soportes contra fuerza bruta; D' unitario."""
import random
from nucleo import *
rng=random.Random(5)
ok=0
for q in (2,3):
    P=pg_points(q)
    for _ in range(40):
        m=rng.randint(4,min(len(P),8))
        S=rng.sample(P,m)
        L=lines_of(S,q)
        if any(len(l)==m for l in L): continue
        w=[1]*m; w[rng.randrange(m)]=rng.randint(2,4)
        if sum(w)>12: continue
        assert hvector_dual(m,L,w)==hvector_bruto(S,q,w),(S,w)
        ok+=1
print('h por soportes = fuerza bruta en',ok,'casos')
# D' unitario en planos completos y subconjuntos
cnt=0
for q in (2,3,5):
    P=pg_points(q)
    for _ in range(30):
        m=rng.randint(4,len(P))
        S=rng.sample(P,m); L=lines_of(S,q)
        if any(len(l)==m for l in L): continue
        I=ideal_unit(m,L); h=hvector_dual(m,L,[1]*m)
        r=verify_ideal(I,h); assert r[0],r
        cnt+=1
print('D prima unitario verificado en',cnt,'espacios')
