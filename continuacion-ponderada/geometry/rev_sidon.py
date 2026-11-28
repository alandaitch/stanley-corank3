"""Comprueba inmersión cíclica y supresión de pisos auxiliares en sistemas genuinos."""
from itertools import combinations,permutations,accumulate,product
from collections import Counter
from functools import cache
from random import Random
from nbc import href
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'geometria'))
from geometry import complete


def encajar(m,cyc):
    for S in combinations(range(1,cyc),m-1):
        V=(0,)+S
        if len({(a-b)%cyc for a in V for b in V if a!=b})==m*(m-1):return V
    raise ValueError


def control(m,cyc,bloques,rng):
    S=encajar(m,cyc);R=set(S)
    Q=complete([{S[j] for j in row} for row in bloques],R)
    plat=[frozenset((x+h)%cyc for x in L) for L in Q if len(L)>=3 for h in range(cyc)]
    L=complete(plat,range(cyc))
    assert {frozenset((x+1)%cyc for x in ell) for ell in L}==set(L)
    assert {frozenset(ell&R) for ell in L if len(ell&R)>=2}==set(Q)
    D=cyc-m;t=D+1;w={p:rng.randint(1,4) for p in R};wt={i:t*w[i] if i in R else 1 for i in range(cyc)}
    rank3=lambda a,ls:not any(a<=q for q in ls)
    # Para los ejemplos se intenta primero borrar auxiliares; sirve para comprobar el espesor cero.
    @cache
    def f(active,prev):
        choices=sorted(active,key=lambda i:(i not in R,i))
        # Poner prioritariamente un auxiliar al principio.
        if not prev:choices.sort(key=lambda i:i in R)
        for p in choices:
            rest=active-{p}
            gr=[J&rest for J in L if p in J and J&rest]
            def value(g):return sum(wt[x] for x in g)
            ordered=sorted(gr,key=lambda g:(-value(g),min(g)))
            # En los ejemplos sólo precisamos un testigo, no exhaustividad.
            for order in (ordered,list(reversed(ordered)),sorted(gr,key=min)):
                cuts=tuple(accumulate(map(value,order)))[:-1]
                if prev and any(not any(c<=b<=c+wt[p] for b in prev) for c in cuts):continue
                if not rank3(rest,L):return [(p,order)]
                tail=f(rest,cuts)
                if tail:return [(p,order)]+tail
        return None
    out=f(frozenset(range(cyc)),())
    if out is None:return 0,0
    perfil=None;G=set();h=0;rest=set(R);ceros=0
    for p,gr in out:
        if p not in R:ceros+=1;continue
        rest.remove(p);gg=[X&R for X in gr if X&R]
        assert set(map(frozenset,gg))=={l&rest for l in Q if p in l and l&rest}
        cs=list(accumulate(sum(w[x] for x in g) for g in gg));n=cs[-1]
        E={(x,y) for c in cs[:-1] for x in range(n-c) for y in range(c)}
        assert perfil is None or E<=perfil
        G.update((x,y,z) for x,y in E for z in range(h,h+w[p]));h+=w[p];perfil=E
        if not rank3(rest,Q):break
    assert not rank3(rest,Q)
    ll=[{S.index(x) for x in g} for g in Q]
    hv=href(ll,[w[x] for x in S]);gg=Counter(map(sum,G))
    assert [gg[i] for i in range(len(hv))]==hv
    return ceros,len(G)

if __name__=='__main__':
    rng=Random(7883);st=Counter()
    for m,n,blocks in [(3,7,[]),(4,13,[]),(4,13,[(0,1,2)]),(5,21,[(0,1,2),(2,3,4)])]:
        for _ in range(3):
            z,g=control(m,n,blocks,rng);st['inmersiones']+=1
            if g:st['pilas proyectadas']+=1;st['pisos de espesor cero']+=z;st['monomios originales']+=g
    print(dict(st))
