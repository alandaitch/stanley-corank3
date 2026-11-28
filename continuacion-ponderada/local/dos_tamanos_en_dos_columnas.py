"""Clasificaciones unitaria y universal contra el autómata físico de dos columnas."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd
from rev_placa_bipartita_completa import shapes

def oracle(m,n,U,V,k):
    types=sorted({m,n}-{1});goal=tuple(U*(m==t)+V*(n==t) for t in types);choices=set()
    for s in [1,*types]:
        for seq in shapes(s):
            if set(seq)<=set(types):choices.add((s,tuple(seq.count(t) for t in types)))
    elems=sorted(choices,reverse=True)
    @lru_cache(None)
    def f(k,goal):
        if not k:return not any(goal)
        for h,cs in elems:
            if h<=k and all(x>=y for x,y in zip(goal,cs)):
                if f(k-h,tuple(x-y for x,y in zip(goal,cs))):return True
        return False
    return f(k,goal)

if __name__=='__main__':
    st=Counter()
    for m in range(1,11):
        for n in range(m+1,14):
            ok=n==m+1 or n%m==0 or (n+1)%m==0
            d=gcd(m,n);U0=n//d;V0=m//d
            assert oracle(m,n,U0,V0,m*U0)==ok
            st['tipos']+=1
            if ok:continue
            for U,V in product(range(8),repeat=2):
                if (m*U+n*V)%2:continue
                assert oracle(m,n,U,V,(m*U+n*V)//2)==(U%2==V%2==0)
                st['perfiles_malos']+=1
            t=d+(d%2==0);U=t*U0;V=t*V0
            rows=[{(i*n+j)%U for j in range(n)} for i in range(V)]
            assert all(len(v)==n for v in rows)
            assert all(sum(j in v for v in rows)==m for j in range(U))
            assert not oracle(m,n,U,V,m*U)
            st['subgrillas_genuinas']+=1
    print(dict(st))
