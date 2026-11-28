"""Contrasta todos los grupos contra las secantes y todos los grados contra las rectas."""
from itertools import combinations,accumulate
from collections import Counter
from random import Random
from math import gcd
from tres_rectas_libres import verifica_vector

def caso(rng,n):
    aristas=list(combinations(range(n),2));rng.shuffle(aristas)
    colores=[]
    for i,j in aristas:
        if rng.randrange(4)==0:continue
        posibles=[g for g in colores if all(i not in e and j not in e for e in g)]
        if posibles and rng.randrange(5):rng.choice(posibles).append((i,j))
        else:colores.append([(i,j)])
    h=len(colores)
    if h<2:return Counter()
    w=[rng.randint(1,8) for _ in range(n)]
    d=gcd(*w);gs=[];mx=[]
    for g in colores:
        pares=[set(t) for t in g];usados=set.union(*pares)
        gr=pares+[{i} for i in range(n) if i not in usados]
        rng.shuffle(gr);gs.append(gr)
        mx.append(max(sum(w[v] for v in u) for u in gr))
    wa=[rng.randint(1,9)]+[max(1,m-d)+rng.randint(0,3) for m in mx[:-1]]
    V=sum(w);todo=w+wa
    O=[x for g in gs[-1] for x in sorted(g)]
    P=list(accumulate(w[x] for x in O))[:-1]
    ap=[(a,b-a,V-b) for a,b in combinations(P,2)]
    for i in range(h-1,-1,-1):
        partes=[sum(w[v] for v in u) for u in gs[i]]
        if i+1<h:partes.append(sum(wa[i+1:]))
        cortes=list(accumulate(partes))[:-1];total=sum(partes)
        assert all(any(x<=t<=total-z for t in cortes) for x,y,z in ap)
        ap=[(x,wa[i]+y,z) for x,y,z in ap]+[(t,wa[i],total-t) for t in cortes]
    L=[set(range(n,n+h))]
    for pos,gs0 in enumerate(colores):
        for i,j in gs0:L.append({n+pos,i,j})
    vol=verifica_vector(ap,todo,L)
    return Counter(sistemas=1,monomios=vol,anclas=h)
if __name__=='__main__':
    rng=Random(841770);s=Counter()
    for i in range(130):s.update(caso(rng,rng.randint(4,11)))
    print(dict(s))
