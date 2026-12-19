"""Control numérico de Dos tramos finales. 19/12/2026. Codex (OpenAI).
Ningún humano revisó este texto. No hay prueba general.
"""
from functools import lru_cache
from collections import Counter
from itertools import chain

@lru_cache(None)
def supply(caps, z, d):
    if not caps:
        assert z == 0
        return 0
    H = max(caps)
    assert z <= H
    def offers(swapped):
        paid = set(range(1, z+1))
        if swapped:
            paid.remove(swapped)
            paid.add(d)
        assert len(paid) == z
        assert sum(k <= d for k in paid) == min(z, d)
        assert (not z or not 1 <= d <= H or d in paid)
        total = 0
        for k in range(1,H+1):
            rest = sum(w >= k for w in caps) - (k in paid)
            assert rest >= 0
            total += rest//2
        return total
    if z and z < d <= H:
        return max(offers(skip) for skip in range(1,z+1))
    return offers(0)

def pair(a, j):
    return j, a-j

def solve(a,D,m,n):
    h=a//2
    W=tuple(chain.from_iterable(pair(a,j) for j in range(1,D//2+1))) + ((h,) if D%2 else ())
    assert len(set(W)) == D and set(a-w for w in W)==set(W)
    E=m+n
    if m==n==a-1:
        k=D-4
        center=tuple(range((a-k+1)//2,(a+k+1)//2))
        assert len(center)==k and set(a-w for w in center)==set(center)
        assert set(center).isdisjoint((1,2,a-1,a-2))
        M=(a-1,)+center
        N=(a-2,)
        for d in range(a-1):
            assert supply(M,m,d)+supply(N,n-1,d)>=(D*a//2-E)//3
        return a-1
    M=pair(a,1)
    if n==0:
        M=W
    elif D==7 and E<=h:
        M+= (h,)
    elif D==8 and (E<=a-2 or (E<=a and n>=4)):
        M+=pair(a,2)
    elif D==9 and E<=3*h-2:
        M+=pair(a,2)+(h,)
    N=tuple(w for w in W if w not in M)
    for d in range(a+1):
        assert supply(M,m,d)+supply(N,n,d)>=(D*a//2-E)//3,(a,D,m,n,d,M,N)
    return a+1

tot=Counter()
for D in range(7,15):
    for a in range(D+1,28,2):
        for m in range(a):
            for n in range(m+1):
                tot[D]+=solve(a,D,m,n)
print(sorted(tot.items()))
print(sum(tot.values()))
