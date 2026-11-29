"""h-vector del dual por fuerza bruta sobre elementos (n<=13): f-vector de independientes de M."""
import itertools, math
from trop import matroid_rank_fn
def h_brute(blocks, a):
    m=len(a); el=[p for p in range(m) for _ in range(a[p])]; n=len(el)
    rk=matroid_rank_fn(blocks,m); r=rk(range(m)); d=n-r
    f=[0]*(d+1)
    for mask in range(1<<n):
        A=[el[i] for i in range(n) if mask>>i&1]
        comp=set(el[i] for i in range(n) if not mask>>i&1)
        k=len(A)
        if k<=d and rk(comp)==r: f[k]+=1
    h=[0]*(d+1)
    for k in range(d+1):
        for i in range(d-k+1): h[k+i]+=f[k]*math.comb(d-k,i)*(-1)**i
    return h
