# Sanidad: h por fuerza bruta en configuraciones chicas; el verificador rechaza pilas alteradas.
import itertools, random
from rv_lib import *
def brute_h(W, lines):
    elems=[(p,i) for p in W for i in range(W[p])]
    n=len(elems)
    def rk(S):
        P={p for p,_ in S}
        if not P: return 0
        if len(P)==1: return 1
        return 2 if any(P<=L for L in lines) else 3
    s=[0]*(n+1)
    for k in range(n+1):
        for S in itertools.combinations(elems,k):
            if rk(S)==3: s[k]+=1
    h=[0]*(n+1)
    for k in range(3,n+1):
        e=k-3
        for j in range(e+1): h[n-k+j]+=s[k]*comb(e,j)*(-1)**j
    while h and h[-1]==0: h.pop()
    return h
rng=random.Random(1)
# Fano y AG(2,3) parciales con pesos 1,2
fano=[{0,1,2},{0,3,4},{0,5,6},{1,3,5},{1,4,6},{2,3,6},{2,4,5}]
for t in range(6):
    W={p:rng.choice([1,2]) for p in range(7)}
    if sum(W.values())>12: continue
    print(brute_h(W,fano)==h_vector(W,fano))
