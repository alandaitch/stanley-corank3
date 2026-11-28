"""Contrasta las cotas del tablero firmado sobre espacios apuntados por varias clases dobles."""
from itertools import combinations
from collections import Counter
from math import comb,isqrt
from random import Random
from una_clase_doble import finish,affine
from tablero_rayos import allocate

def verify(lines,marked,stats):
    t=len(marked)
    weights=lambda L:len(L)+len(set(L)&marked)
    allp=set().union(*lines);n=len(allp)+t
    ranked=sorted(lines,key=weights,reverse=True);A,B=ranked[:2]
    K=weights(A);J=weights(B)-2;k=n-K
    e=sum(not (set(L)&marked) for L in ranked)
    delta=sum(max(0,len(set(L)&marked)-1) for L in ranked)
    signed=e+t-1-delta
    degree={p:sum(p in L for L in ranked) for p in marked}
    assert signed==len(lines)-1-sum(v-1 for v in degree.values())
    assert delta<=comb(t,2)
    if J+1>=3*t:assert e>=(J+1-2*t)*(J+1-3*t)
    da=len(set(A)&marked)
    outside=len(allp-set(A)-marked)
    assert outside==k-2*(t-da)
    assert e*(J+1)>=outside*max(0,K-t-da)
    u=outside
    # Una recta por un doble contiene hasta J+1 unidades fuera de la principal.
    assert e*(J+2)*(J+1)>=u*(u-1-t*J)
    if outside:assert e>=K-t-da
    if J==k:
        assert allp==set(A)|set(B)
        return
    assert J<k
    R=[sum(max(0,weights(L)-i-1) for L in ranked[1:]) for i in range(1,J+1)]
    if J==0:return
    T=k//2
    if J>=2:T=min(T,(k+1+isqrt(sum(weights(L)>=3 for L in ranked[1:])))//3)
    if signed>=T+comb(J,2):
        stats['presupuesto']+=1
        assert allocate([k]*K+list(range(k-1,0,-1)),R)[0]=='ok'
    if t==2 and J>=3:assert e>=(J-3)*(J+1)
    for kind,cond in [('J_grande',J>=100*(t+1)),('k_grande',k>=8*(t+1)*(J+2)**2),
                      ('dos_J',t==2 and J>=17)]:
        if cond:
            assert signed>=T+comb(J,2)
            stats[kind]+=1
    stats['casos']+=1

def main():
    rng=Random(910731);stats=Counter()
    for _ in range(1450):
        m=rng.randint(8,64);long=[];occupied=set()
        for _ in range(2*m):
            L=tuple(sorted(rng.sample(range(m),rng.randint(3,min(m-1,12)))))
            ed=set(combinations(L,2))
            if occupied.isdisjoint(ed):
                occupied|=ed;long.append(L)
        ls=finish(m,long);d=rng.randint(1,min(9,m-2))
        verify(ls,set(rng.sample(range(m),d)),stats)
    for q in [5,7,11,17,23]:
        ls=affine(q)
        for t in [1,2,3]:
            verify(ls,set(rng.sample(range(q*q),t)),stats)
    # Histogramas e incidencias de dos rectas largas con plazas ordinarias.
    # Se construyen todas las parejas realmente existentes.
    for t in (1,2,3):
        width=100*(t+1)+3;m=2*width+2
        ls=finish(m,[tuple(range(width)),tuple(range(width,2*width))])
        verify(ls,set(rng.sample(range(m),t)),stats)
    verify(finish(450,[]),{0,1},stats)
    print(dict(stats))
if __name__=='__main__':main()
