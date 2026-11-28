"""Control independiente del criterio mixto, con geometrías y D original."""
from collections import Counter
from itertools import combinations
from random import Random
from math import comb
from incidence import arrangement
from revision_prima import exact_multicomplex

def audit(n,lines,stats):
    dims=sorted(map(len,lines),reverse=True)
    K=dims.pop(0)
    k=n-K
    J=max(dims)-2
    if not J:
        return
    B=[sum(value>=j+2 for value in dims) for j in range(J+1)]
    needs=[sum(B[i:]) for i in range(1,J+1)]
    R=tuple(needs)
    free=[k]*K+list(range(k-1,0,-1))
    reserved=[]
    c=[0]*J
    chainlist=[]
    forcedblock=set()
    for j in range(1,J):
        i=j+1
        if R[j]<=k:
            continue
        c0=B[i]-J+i
        # Falla el criterio previo usando la nueva vida B, a veces más estricta que β_j.
        if c0<=0 or c0+(i+1)*comb(c0,2)<=R[j]-k:
            forcedblock.add(i)
    if forcedblock:
        stats['espacios_con_pares_candidatos']+=1
    while any(needs):
        p=len(needs)
        q=0
        while q<p and len(free)>q+1 and needs[q]>=free[q+1]:
            q+=1
        offers=free.copy()
        labels=free[1:q+1]+needs[q:]
        if q:
            del free[:q+1]
        chainlist.append(tuple(v for v in labels if v))
        N=sum(r<offers[0] for r in reserved) if offers else 0
        for j in range(q+1,p):
            i=j+1
            if not needs[j]:
                continue
            assert labels[j-1]>labels[j]
            savings=c[j]<B[i]-J+i
            block=len(offers)>i and offers[i]==k and c[j]==0
            if R[j]<=k or len(chainlist)==1:
                continue
            assert savings or block,(n,K,J,j,B[i],c[j])
            if savings:
                assert labels[j-1]-labels[j]>=N+1
            if i in forcedblock:
                stats['pares_candidatos_en_salidas']+=1
                if block:
                    stats['pares_candidatos_con_bloque']+=1
        for t in range(q):
            if offers[t+1]<k:
                c[t]+=1
        for j in range(q,p):
            if not labels[j]:
                continue
            for _ in range(2 if j==0 else 1):
                row=min(x for x in free if x>=labels[j])
                free.remove(row)
                reserved.append(row)
        needs=[needs[j]-labels[j] for j in range(q)]
    stats['espacios']+=1
    if n<=26:
        exact_multicomplex(n,K,lines,chainlist)
        stats['multicomplejos']+=1

if __name__=='__main__':
    stats=Counter()
    rng=Random(662143)
    for s in range(3,17):
        for K in range(4,24):
            n,lines=arrangement([K]*s,{p:True for p in combinations(range(s),2)})
            audit(n,lines,stats)
        for _ in range(120):
            sizes=[rng.randrange(3,18) for i in range(s)]
            n,lines=arrangement(sizes,{p:rng.random()<.8 for p in combinations(range(s),2)})
            audit(n,lines,stats)
    print(dict(stats))
