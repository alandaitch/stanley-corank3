"""Comprueba columnas con marcas constantes y su matriz simétrica integral."""
from collections import Counter
from itertools import accumulate,product
from math import isqrt

def matrix(a,g):
    if a==0:return []
    if not a<=g:raise ValueError('ancho insuficiente')
    if g>=2*a:
        multiple=(g-a)//a
        x=matrix(a,a);y=matrix(a,g-multiple*a)
        return [[multiple*x[i][j]+y[i][j] for j in range(a)] for i in range(a)]
    low=max(0,g-a-1);little=matrix(low,g);rows=[[0]*a for _ in range(a)]
    for i in range(low):rows[i][:low]=little[i]
    if g==a:rows[a-1][a-1]=1
    for t in range(low+1,min(g-1,a)+1):
        rows[t-1][t-1]+=1;rows[t-1][g-t-1]+=1
    return rows

def trial(a,g,full):
    A=matrix(a,g)
    assert all(A[i][j]==A[j][i] for i in range(a) for j in range(a))
    rows=[[j for j in range(1,a+1) for _ in range(vec[j-1])] for vec in A]
    assert all(sum(row)==g for row in rows)
    if not full:return 0
    H=Counter();prev=[]
    # Cada columna x contiene una cantidad de celdas dependiente de su franja.
    for t in range(1,a+1):
        marked={v-1 for v in accumulate(rows[t-1])}
        for x in reversed(range(g)):
            col=[]
            for y in range(t*g):
                vertical=col[-1] if col else 10**6
                # Recorremos los y decrecientes. La columna previa tiene menos alturas.
                j=t*g-1-y
                east=prev[-1-j] if j<len(prev) else 10**6
                d=0 if x in marked else min(east,vertical)+1
                col.append(d);H[d]+=1
            prev=col
    assert H=={j:g*g*(a-j) for j in range(a)}
    return sum(H.values())

def real(q,s):
    def mul(u,v):
        if q not in (4,8,16,32):return u*v%q
        mod={4:7,8:11,16:19,32:37}[q];prod=0
        while v:
            if v&1:prod^=u
            u*=2;v//=2
            if u>=q:u^=mod
        return prod
    def plus(x,y):return x^y if q in (4,8,16,32) else (x+y)%q
    for i in range(s):
        for j in range(i):
            pairs={(plus(mul(i,u),v) if i<q else u,plus(mul(j,u),v) if j<q else u) for u,v in product(range(q),repeat=2)}
            assert len(pairs)==q*q

def main():
    stats=Counter()
    for a in range(1,50):
        for g in range(a,4*a+4):
            stats['matrices']+=1;trial(a,g,False)
    for g in (3,4,5,7,8,11,13,16,17,19,23,29,31,32):
        for s in sorted({3,g//2+2,g,g+1}):
            real(g,s)
            stats['celdas']+=trial(s-1,g,True);stats['disenos']+=1
    print(dict(stats))
if __name__=='__main__':main()
