"""Contraejemplo matroidal al descenso por una clase de residuos."""
from collections import Counter
from itertools import product
from math import comb
from redondear import Hil

def vector_por_subconjuntos(rows,w):
    n=sum(w);d=n-3
    pts=[p for p,a in enumerate(w) for _ in range(a)]
    f=Counter()
    for bits in product([0,1],repeat=n):
        supp={p for p,b in zip(pts,bits) if b==0}
        if len(supp)>=3 and not any(supp<=line for line in rows):
            f[sum(bits)]+=1
    return [sum((-1)**(j-i)*comb(d-i,j-i)*f[i] for i in range(j+1)) for j in range(d+1)]

if __name__=='__main__':
    ll=[{0,3,4},{1,2,4}]
    w=[1,1,2,2,1]
    h=vector_por_subconjuntos(ll,w)
    U=[(3,5,6),(4,6,4),(5,4,5),(6,5,3)]
    H=Hil(U)
    assert H==vector_por_subconjuntos(ll,[2*z for z in w])
    cube=set().union(*(set(product(*(range(c) for c in v))) for v in U))
    print('h original:',h,'h doble:',H)
    for eps in product(range(2),repeat=3):
        R={tuple(q//2 for q in z) for z in cube if tuple(q%2 for q in z)==eps}
        cc=Counter(map(sum,R)); hrs=[cc[j] for j in range(max(cc)+1)]
        print(eps,hrs)
        assert hrs!=h
