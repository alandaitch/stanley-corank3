"""Contrasta las cotas de los dos lápices sobre planos y restricciones auténticas."""
from collections import Counter
from itertools import combinations,product
from math import comb
from random import Random
from una_clase_moderada import algorithm
from rev_dos_dobles_macro import arriba, rondas, max_pares

def PG(p):
    pts=list(product(range(p),repeat=2))
    pts=[(1,x,y) for x,y in pts]+[(0,1,z) for z in range(p)]+[(0,0,1)]
    return [frozenset(i for i,v in enumerate(pts) if sum(a*b for a,b in zip(v,g))%p==0) for g in pts]

def analyze(ls,x,y,stats):
    pts=set().union(*ls);D={x,y};W=len(pts)-2
    ext=[L for L in ls if not L&D];common=next(L for L in ls if D<=L);f=len(common)-2
    groups=[[L-{z} for L in ls if z in L and L!=common] for z in (x,y)]
    if not ext or min(map(len,groups))==0:return
    w=lambda L:len(L)+len(L&D)
    A,B=sorted(ls,key=w,reverse=True)[:2]
    e=len(ext);H=max(map(len,ext));I=sum(map(len,ext));K=w(A);J=w(B)-2;k=W+4-K
    s=sum(map(len,groups));n=W-f
    assert sorted(i for G in groups[0] for i in G)==sorted(pts-common)
    assert sorted(i for G in groups[1] for i in G)==sorted(pts-common)
    assert sum(comb(len(g),2) for gs in groups for g in gs)+comb(f,2)+sum(comb(len(L),2) for L in ext)==comb(W,2)
    assert H<=len(groups[0])+bool(f) and H<=len(groups[1])+bool(f)
    maxim=max(len(g) for gs in groups for g in gs)
    I0=H+e-1+(H-2)*(W-H)
    assert e>=f*maxim and I>=e+f*maxim+(n-maxim)*(maxim-1)
    assert I>=I0 and I>=I0+s+2*bool(f)-2*H and s+e>=W
    for h in range(1,maxim+1):
        assert I>=I0+2*n-2*H*h-sum(max(0,len(g)-h) for gs in groups for g in gs)
    inside=len(A&D);vb=len(B&D);z=len(A&B&D);c=len((A&B)-D)
    u=K-2*inside-c;v=J+2-2*vb-c;outside=k-4+2*inside
    assert e>=u*v-(2-inside-vb+z)*min(u,v)+int(inside==0)+int(vb==0)
    assert e*(J+2)*(J+1)>=outside*(outside-2*J+1)
    if outside:
        assert e>=int(inside==0)+max(K-inside-2,arriba(outside*(K-inside-2),J+1))
        assert e>=int(inside==0)+(K-2*inside)*arriba(outside-(2-inside)*(J-1),J+1)
    eligible=all(sum(len(g)>=3 for g in gs)>=2 for gs in groups)
    if not eligible or J>=k or J<1:return
    second=min(J+2,H)
    assert (e-1)*(second-1)>=(H-2)*(W-H)
    mp=J if K>J+2 and K in (H,f+4) else K-2
    parts=max(2,H-bool(f));cap=comb(H,2)+(e-1)*comb(second,2)
    assert comb(W,2)<=comb(f,2)+max_pares(n,parts,mp)+max_pares(n,parts,J)+cap
    R=[sum(max(0,w(L)-1-i) for L in ls if L!=A) for i in range(1,J+1)]
    assert 2*R[0]+sum(R[1:])+e==K*k+comb(k,2)
    run=algorithm(K,k,R);assert run
    T,_,zero,_=run
    assert T<=rondas(k,J,e,n)
    stats['tableros']+=1;stats['rondas_con_cargo']+=T;stats['excesos_presupuesto_crudo']+=e<k//2+comb(J,2)
    stats['excesos_presupuesto_fino']+=e<rondas(k,J,e,n)+comb(J,2)-comb(zero,2)

def main():
    r=Random(47139);stats=Counter()
    for prime in (3,5,7,11):
        base=PG(prime);N=len(base)
        for trial in range(28):
            ps=set(range(N)) if trial<3 else set(r.sample(range(N),r.randint(N//2,N)))
            lines=[S&ps for S in base if len(S&ps)>=2]
            assert sum(comb(len(l),2) for l in lines)==comb(len(ps),2)
            for rep in range(3):
                x,y=r.sample(sorted(ps),2);analyze(lines,x,y,stats);stats['geometrías_apuntadas']+=1
    print(dict(stats))
if __name__=='__main__':main()
