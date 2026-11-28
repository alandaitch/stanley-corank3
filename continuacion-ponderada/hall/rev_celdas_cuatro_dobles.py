"""Compara con las incidencias verdaderas cada cota sobre sus cuatro celdas."""
from collections import Counter
from itertools import combinations,product
from math import comb
from random import Random
from panales_genericos import lineas


def capacidad(n,minimo,techo):
    g=max(minimo,(n+techo-1)//techo)
    assert n>=g
    a=[1]*g;r=n-g
    for i in range(g):
        inc=min(r,techo-1);a[i]+=inc;r-=inc
    assert r==0
    return sum(comb(z,2) for z in a)


def chequear(ls,db,st):
    puntos=set().union(*ls);un=puntos-db;V=len(un)
    if len(db)!=4:return
    pu=[l for l in ls if not l&db];e=len(pu)
    if not e:return
    H=max(map(len,pu));w=lambda l:len(l)+len(l&db)
    lns=sorted(ls,key=w,reverse=True);A,B=lns[:2];K=w(A);J=w(B)-2
    if J<1:return
    I=sum(map(len,pu))
    eub=H+(e-1)*min(H,J+2)
    assert I<=eub and I*(I-V)<=V*e*(e-1)
    assert I>=max(H+2*(e-1),H+e-1+max(0,H-4)*(V-H))
    cap=J
    while cap>=2 and (H-1)*(cap-1)-3*min(H-1,cap-1)+1>e:cap-=1
    for l in lns[1:]:
        if l&db:assert len(l&un)<=cap
    u=un-A;G=len(A&un);a=len(A&db);b=len(B&db)
    pc=sum(comb(len(l),2) for l in pu)
    cpc=pc+(comb(G,2) if a else 0)
    for p in db:
        vals=[len(l&un) for l in ls if p in l and l!=A and l&un]
        n=len(u) if p in A else V
        assert sum(vals)==n
        capn=capacidad(n,max(0,H-int(p in A and G>0)),cap)
        assert sum(comb(z,2) for z in vals)<=capn;cpc+=capn
    assert cpc>=comb(V,2)
    z=Counter()
    for v in un:
        used={p for l in (A,B) if v in l for p in l&db}
        covered=set().union(*(l&un for l in (A,B) if v in l))-{v}
        forced=sum(v in l and not l&db for l in (A,B))
        res=max(0,V-1-len(covered)-(4-len(used))*(J-1))
        bound=max(forced+(res+H-2)//(H-1),0 if v in A else K-4-a,0 if v in B else J-2-b)
        deg=sum(v in l for l in pu)
        assert bound<=deg;z['grados']+=bound;z['momento']+=comb(bound,2)
    assert z['grados']<=I and z['momento']<=comb(e,2)
    st['geometrías auténticas']+=1;st['grados puntuales']+=V
    st['con lápiz recortado']+=int(cap<J)
    st['pares puros introducidos']+=pc


def main():
    rng=Random(11743);st=Counter()
    for i in range(280):
        pts=rng.sample([(x,y) for x in range(8) for y in range(7)],rng.randrange(8,53))
        ls=lineas(pts);chequear(ls,set(rng.sample(range(len(pts)),4)),st)
    for q in (2,3,5,7,11):
        pts=[(x,y) for x in range(q) for y in range(q)]
        ls=[]
        for a in range(q+1):
            for b in range(q):
                ls.append({i for i,(x,y) in enumerate(pts) if (x if a==q else y-a*x)%q==b})
        for _ in range(30):
            sel={i for i in range(q*q) if rng.random()<.8}
            if len(sel)<6:continue
            gr=[l&sel for l in ls if len(l&sel)>=2]
            chequear(gr,set(rng.sample(sorted(sel),4)),st)
    for x in range(2,32):
        pts=[(i,0) for i in range(x+4)]+[(i,1) for i in range(x+13)]
        chequear(lineas(pts),set(range(4)),st)
    assert st['con lápiz recortado']>=30
    print(dict(st))


if __name__=='__main__':main()
